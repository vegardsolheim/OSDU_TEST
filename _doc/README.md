<a name="TOC"></a>

[[_TOC_]]

# Installation, Environment

## git

Install a local git client to interact with the GitLab repositories. 
Installation details can be found on
https://git-scm.com/book/en/v2/Getting-Started-Installing-Git.

### Known `git` Issue Buffer Size

Over time some files in the schema repo have grown, e.g., generated reports, reference value manifests, etc. If you
encounter the following git error on push requests, this is due to buffer size issue:

<details>

<summary markdown="span">Failed git push command, log and error message "error: RPC failed; HTTP 500 curl 22 The requested URL returned error: 500"</summary>

```shell
11:54:40.012: [schema] git -c core.quotepath=false -c log.showSignature=false push --progress --porcelain origin {{some-commit-id}}:refs/heads/{{some-branch-name}}
Enumerating objects: 9, done.
Counting objects:  11% (1/9)
Counting objects:  22% (2/9)
Counting objects:  33% (3/9)
Counting objects:  44% (4/9)
Counting objects:  55% (5/9)
Counting objects:  66% (6/9)
Counting objects:  77% (7/9)
Counting objects:  88% (8/9)
Counting objects: 100% (9/9)
Counting objects: 100% (9/9), done.
Delta compression using up to 8 threads
Compressing objects:  20% (1/5)
Compressing objects:  40% (2/5)
Compressing objects:  60% (3/5)
Compressing objects:  80% (4/5)
Compressing objects: 100% (5/5)
Compressing objects: 100% (5/5), done.
Writing objects:  20% (1/5)
Writing objects:  40% (2/5)
Writing objects:  60% (3/5)
Writing objects:  80% (4/5)
error: RPC failed; HTTP 500 curl 22 The requested URL returned error: 500
send-pack: unexpected disconnect while reading sideband packet
Writing objects: 100% (5/5), 1.07 MiB | 1.38 MiB/s
Writing objects: 100% (5/5), 1.33 MiB | 1.63 MiB/s, done.
Total 5 (delta 3), reused 0 (delta 0), pack-reused 0
fatal: the remote end hung up unexpectedly
Done
```
</details>

As with so many other cases, searching for the error message returns
a [stackexchange post](https://stackoverflow.com/questions/44780221/git-push-failing-http-500-curl-22-the-requested-url-returned-error-500-internal).
The recommendation is to run this command for a repo specific update

```shell
git config http.postBuffer 157286400 
```

or a global buffer setting

```shell
git config --global http.postBuffer 524288000
```

### Known `git` Issue, 'Secrets'

This issue does not yet appear on OSDU Member GitLab repos, but OSDU Community GitLab repos are set up to prevent 
'secrets' from being published accidentally. Push operations will then fail by default, if a secret code, e.g., a
checksum code is found and mistaken for a secret. The default push command can be overridden by:

```shell
git push -o ignoreSecrets
```

## Java

The [OsduSchemaComposer application](./OsduSchemaComposer.md) invokes Java  and thus requires a Java client installed 
on the machine running the script. Please make sure that Java is installed. To find out whether Java is installed:

**On Unix/MacOS:** 
```shell
where java
```
**On Windows**
```shell
which java
```

If no Java is found:

### How to install Java

Please refer to the online resource on ["How to install Java"](https://www.java.com/en/download/help/download_options.html).

## Python
Install Python with the guidance of https://www.python.org/downloads/.
The code **_requires_** Python 3.9 or higher to run but has only been tested with 3.9.

## IDE (PyCharm) 
Using an IDE (integrated development environment) has a lot of advantages, e.g.
git integration, Python syntax checking, Python execution, etc. It is recommended to
use the Community edition of PyCharm by Jetbrains, see
https://www.jetbrains.com/help/pycharm/installation-guide.html.

## GraphViz
The E-R diagrams are generated using PlantUML, which depends on GraphViz components.
* Follow the instructions https://www.graphviz.org/download/.
* E.g. for Windows 
  1. download the contents of the zip file to, e.g., Windows `c:\Program Files\Graphviz`
  2. set up the environment variable GRAPHVIZ_DOT 
  3. try the following test command from the project root (Windows):
```shell script
C:\ >java -jar _jar\plantuml.jar -testdot
The environment variable GRAPHVIZ_DOT has been set to D:\Program Files\Graphviz\bin\dot.exe
Dot executable is D:\Program Files\Graphviz\bin\dot.exe
Dot version: dot - graphviz version 2.39.20160612.1140 (20090106.0545)
Installation seems OK. File generation OK
``` 

Back to the [TOC](#TOC)

## GitLab Authorization

1. Navigate to the User setting in the top-right corner of the GitLab repo window.</br>
   ![GitLabUserSettings](_illustrations/GitLabUserSettings1.png)
1. Open the Personal Access Token page</br>
   ![GitLabPersonalAccessToken1](_illustrations/GitLabPersonalAccessToken1.png)
   Provide a name, check options.
1. Copy the generated access token</br>
   ![GitLabPersonalAccessToken2](_illustrations/GitLabPersonalAccessToken2.png) 
   such that it can be used below
1. Obtain the git URL by</br> 
   ![GitCloneURL](_illustrations/GitCloneURL.png)
1. Create the clone command:
```shell
git clone https://<username>:<personal-access-token>@gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema.git <target_dir>
cd <target_dir>
git fetch
```
Then let PyCharm open the folder `<target_dir>` and start editing. Any further 
interaction with git can be done either
* via the IDE's menu options</br>
  ![GitSourceControlsPyCharm](_illustrations/GitSourceControlsPyCharm.png)
* or via the command line (or in the IDE's terminal window).  

### GitLab Personal Access Token (PAT) Update

If the personal access token needs to be updated, the following command (in a terminal window) can update and restore
GitLab access:

```shell
git remote set-url origin https://<username>:<personal-access-token>@gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema.git
```

Back to the [TOC](#TOC)

## virtualenv and requirements.txt

It is good practice using a virtual environment, `vitualenv` to run the Python scripts.
The virtual environment can be created in the IDE's project settings. A new virtual environment is required when
upgrading, e.g., the Python version or upgrading certain packages — the previous 'running' version can be kept 
unchanged. 

### Creating a virtualenv (Once)

If you are **_not_** using an IDE, a virtual environment can be created with the sequence below. A good convention is to
place the virtual environment as a subdirectory of the project with the name `venv`:

**Windows**
```shell
python -m venv C:\path\to\the\cloned\schema-project\venv
venv/Scripts/activate
pip install -r requirements.txt 
```
The command prompt is changed to `(venv) `.

**Unix/MacOS**
```shell
python -m venv /path/to/the/cloned/schema-project/venv
source venv/bin/activate
pip install -r requirements.txt 
```
The command prompt is changed to `(venv) `.

---
Back to the [TOC](#TOC)

### Activating virtualenv (each time)

Each time a new terminal shell is opened, the virtual environment must be activated. Change your working directory to the root of the cloned schema project and: 

**Windows**
```shell
venv/Scripts/activate
```

**Unix/MacOS**
```shell
source venv/bin/activate
```

The command prompt is changed to `(venv) `

### Installing Requirements

The Python project dependencies are recorded in [requirements.txt](../requirements.txt). If the dependencies were
changed, it is **required** to update the dependencies. Install the requirements by running 

```shell
 pip install -r requirements.txt 
```

Back to the [TOC](#TOC)

# Connections to other Repositories
The schema generation scripts use environment settings to navigate to other local repositories.

| Environment Variable Name | Description                                                                                                                                                                                                                                                                                                                                                                                             |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| COMMUNITY_SCHEMA_REPO     | path to a local copy of the [OSDU Community Schema GitLab Repository](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master). This repo is used as reference for the generation of change reports. The scripts perform a forced synchronization with the master branch. When interacting with the OSDU Community Schema GitLab Repository, a second local repository may be advised. |

If the environment variable is not set, it is possible to select the folder to the cloned community repository in the
OsduSchemaComposer.py user interface, see [Cloning Community `data-definitions`](./OsduSchemaComposer.md#cloning-community-data-definitions).

# Spell Checking
All titles and descriptions are subject to spell checking. The dictionary of 
special terms, abbreviations and acronyms is located in 
[Proposals/osdu-spelling.dictionary](../Proposals/osdu-spelling.dictionary).
Suspicious words are reported in context of where they occurred. The terms are 
collected in [osdu-spelling.new.dictionary](../Proposals/osdu-spelling.new.dictionary). 
Copy the correct terms into the
[Proposals/osdu-spelling.dictionary](../Proposals/osdu-spelling.dictionary) to
suppress the warnings.

Back to the [TOC](#TOC)

# Script Documentation

The typical usage is through this command, assuming there is a virtual environment set up:

```shell
python OsduSchemaComposer.py -app
```

This command launches the user interface guiding you through the typical
workflow; [detailed documentation can be found here](./OsduSchemaComposer.md).

In rare cases it may be convenient to run scripts from the commandline.

See documentation and error messages in the individual scripts (in the typical sequence of execution):
1. [ProposalGenerator](ProposalGenerator.md)  - to create proposal workbooks from 
   existing schemas with new versions, or empty template workbooks.
   * Generated proposal workbooks must be opened by Microsoft Excel and saved (to calculate the formulae).
2. [OsduSchemaComposer](OsduSchemaComposer.md#command-line-usage) - Schema generation
   * parse new proposals (or all by -force) to create Authoring schemas;
   * convert Authoring schemas to Generated schemas; 
   * determine schema dependencies;
   * determine and report schema changes. 
3. [Examples](Examples.md) - auto-generated examples
   * generate example records for each entity type;
   * validate the auto-generated example records against the schema;
   * or validate OSDU records (e.g. worked examples).
4. [~~ErAnalyzer~~](ErAnalyzer.md) - running ErAnalyzer is no longer recommended; run via the [user interface from the OsduSchemaComposer](./OsduSchemaComposer.md#4-documentation).
   * ~~creating E-R diagrams;~~
   * ~~creating reports for each schema fragment or entity type;~~
   * ~~for reference types, report reference value examples (up to 100);~~
   * ~~report usage.~~
5. [SchemaServiceBootstrapper](SchemaServiceBootstrapper.md) - create resources ready
   to be loaded into the 
   [Schema service](https://community.opengroup.org/osdu/platform/system/schema-service/-/tree/master/).

# Typical Command Sequence
Make sure the environment variables are set up, 
see [Connections to other Repositories](#connections-to-other-repositories).
## 1. Create New Proposals
* Create an entirely new type: <br>
  `python ProposalGenerator.py -g master-data -e OneNewMasterEntity.1.0.0` <br>
  This would create `Proposals/master-data/OneNewMasterEntity.1.0.0.xlsx`
* Create a new version of an existing type: <br>
  `python ProposalGenerator.py -e Wellbore.1.0.0 -v 1.3.0` <br>
  This would create `Proposals/master-data/Wellbore.1.3.0.xlsx`

After creating the proposal workbook(s), open them in Excel to save them. This 
computes the values in cells with formulae. If you forget, the parsing fails.

Back to the [TOC](#TOC)

## 2. Parse Proposals, Compose Schemas, Create Examples, Update Documentation

It is most convenient to run the OsduSchemaComposer with a graphical user interface (GUI). The GUI is launched with the
following command sequence

### Windows

1. cd to the root of the schema repository
2. activate the virtual environment (assumed to be called `venv`)
3. launch the OsduSchemaComposer with GUI

```shell
cd <schema-repo>
venv\Scripts\activate
python OsduSchemaComposer.py -app
```

### MacOS, Linux

1. cd to the root of the schema repository
2. activate the virtual environment (assumed to be called `venv`)
3. launch the OsduSchemaComposer with GUI

```shell
cd <schema-repo>
source venv/bin/activate
python OsduSchemaComposer.py -app
```

Detailed [documentation of the OsduSchemaComposer is provided here](OsduSchemaComposer.md).

![OsduSchemaComposer App-Window](_illustrations/OsduSchemaComposer-AppWindow.png)

Back to the [TOC](#TOC)
  
## 3. Preparation for Deployment
Creates the resources to feed the schema definitions into the Schema Service.
* `python SchemaServiceBootstrapper.py` <br> 
  creates the resources in the 
  SchemaServiceBootstrap folder (excluded in .gitignore).

Back to the [TOC](#TOC)

# Concepts
* [Domain Specific Extensions (Side-Car)](DomainSpecificExtensions.md)

[Back to top-level README](../README.md), back to the [TOC](#TOC)


# Milestone Procedure

For instructions on how to prepare and execute a milestone 'release' for OSDU Data Concepts, please refer to the
instructions in [MilestonePublishProcedure](./MilestonePublishProcedure.md).

[Back to top-level README](../README.md), back to the [TOC](#TOC)
