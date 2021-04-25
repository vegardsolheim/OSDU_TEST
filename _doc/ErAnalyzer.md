# E-R Schema Analysis


## Note: `Graphviz`, `dot` Installation required!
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
# Environment Variables

Environment Variable Name | Description
------------|-----------
REFERENCE_VALUES_REPO | path to a local copy of the [OSDU reference value repo](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/reference-values). 

# `ErAnalyzer.py`
With the output of the [OsduSchemaComposer](OsduSchemaComposer.md)'s 
[dependencies and relationships](../E-R/DependenciesAndRelationships.json) E-R diagrams
can be generated and rendered via [PlantUML](https://plantuml.com/class-diagram). 

When arguments are passed with the -e directive, a single, specified entity E-R diagram is 
generated. Without arguments all JSON schemas under the Generated folder are generated. In addition,
for each entity a markdown documentation is created listing the result of the composition process, i.e. 
all properties, which are included via abstract schema fragments.

Script online help:

```shell script
python ErAnalyzer.py -h
usage: ErAnalyzer.py [-h] [-e E] [-d] [-g]

Analyze the entity relationships, create E-R diagrams (PlantUML) and markdown
documentation for each entity.

  -h, --help          show this help message and exit
  -e E                The entity name to analyze (must match a file name with
                      the same name); no argument: create E-R diagrams for all
                      entities in the Generated folder.
  -priority PRIORITY  prioritize proposed over published reference values,
                      e.g. "Published,Authoring"
  -g                  generate png images from PlantUML files
  -ref_val_workbooks  Create not yet existing reference value workbooks for
                      reference value types
  -skip SKIP          include reference type relationships in E-R diagram

```

### Error messages
Error message| reason
-------------|-------
Error for entity {related-entity}: {error} | Entity-dependency information corrupted, expected keys not found. 
The entity {entity} does not exist: {expected-path} | The entity to be reported on is not found under the `Generated` folder structure.
Error {entity} No item defined {property}. | A property declared as `array` has no `item` defined. 
Error: no schema at {path}. | The `Authoring` schema was not found under the expected path.
Error: no permission to write {path} - file opened in Excel? | When writing a reference value review template file, saving the file failed.
Entity {entity-name} not found in {path} | The requested entity is not found.
Error loading JSON  {path}: {error}. | The schema file contains in valid JSON syntax. The offending file path and the JSON load error is appended to the message.
Error no file for entity with name {path} found. | A file is expected but missing. The path is given in the error message.
Warning: entity {entity-name} not found as target definition. | There is an incorrect pattern definition; no schema exists for the entity name.
Warning: Environment setting "REFERENCE_VALUES_REPO" to connect to the reference-data repository is missing. | Please clone the [reference-data repository](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/reference-values/-/tree/master) and set the "REFERENCE_VALUES_REPO" environment variable to the cloned location.
Warning: md-file for {kind} does not yet exist. Re-run.|Please re-run the ErAnalyzer, the md-file path referenced wasn't loaded into the cache.