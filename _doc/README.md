<a name="TOC"></a>

[[_TOC_]]

# Installation, Environment
## git
Install a local git client to interact with the GitLab repositories. 
Installation details can be found on
https://git-scm.com/book/en/v2/Getting-Started-Installing-Git.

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
  1. download the contents of the zip file to `c:\Program Files\Graphviz`
  1. set up the environment variable GRAPHVIZ_DOT 
  1. try the following test command:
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

## virtualenv, and requirements.txt

It is good practice using a virtual environment, `vitualenv` to run the Python scripts.
The virtual environment can be created in the IDE's project settings. A new virtual environment is required when
upgrading the Python version.

### Installing Requirements
The Python project dependencies are recorded in [requirements.txt](../requirements.txt). 
Install the requirements by running 
```shell
 pip install -r requirements.txt 
```

Back to the [TOC](#TOC)

# Connections to other Repositories
The schema generation scripts use environment settings to navigate to other local repositories.

| Environment Variable Name | Description                                                                                                                                                                                                                                                                                                                                                                                             |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| COMMUNITY_SCHEMA_REPO     | path to a local copy of the [OSDU Community Schema GitLab Repository](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master). This repo is used as reference for the generation of change reports. The scripts perform a forced synchronization with the master branch. When interacting with the OSDU Community Schema GitLab Repository, a second local repository may be advised. |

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
See documentation and error messages in the individual scripts (in the typical sequence of execution):
1. [ProposalGenerator](ProposalGenerator.md)  - to create proposal workbooks from 
   existing schemas with new versions, or empty template workbooks.
   * Generated proposal workbooks must be opened by Microsoft Excel and saved (to calculate the formulae).
1. [OsduSchemaComposer](OsduSchemaComposer.md) - Schema generation
   * parse new proposals (or all by -force) to create Authoring schemas;
   * convert Authoring schemas to Generated schemas; 
   * determine schema dependencies;
   * determine and report schema changes. 
1. [Examples](Examples.md) - auto-generated examples
   * generate example records for each entity type;
   * validate the auto-generated example records against the schema;
   * or validate OSDU records (e.g. worked examples).
1. [ErAnalyzer](ErAnalyzer.md) - reporting
   * creating E-R diagrams;
   * creating reports for each schema fragment or entity type;
   * for reference types, report reference value examples (up to 100);
   * report usage.
1. [SchemaServiceBootstrapper](SchemaServiceBootstrapper.md) - create resources ready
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

it is most convenient to run the OsduSchemaComposer with a graphical user interface (GUI). The GUI is launched with the following command sequence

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
