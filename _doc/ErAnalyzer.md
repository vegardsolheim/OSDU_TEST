# E-R Schema Analysis

With the output of the [OsduSchemaComposer](OsduSchemaComposer.md)'s 
[dependencies and relationships](../E-R/DependenciesAndRelationships.json) E-R diagrams
can be generated and rendered via [PlantUML](https://plantuml.com/class-diagram). 

When arguments are passed with the -e directive, a single, specified entity E-R diagram is 
generated. Without arguments a all JSON schemas under the Generated folder are generated. In addition,
for each entity a markdown documentation is created listing the result of the composition process, i.e. 
all properties, which are included via abstract schema fragments.

Script online help:

```shell script
python ErAnalyzer.py -h
usage: ErAnalyzer.py [-h] [-e E] [-d] [-g]

Analyze the entity relationships, create E-R diagrams (PlantUML) and markdown
documentation for each entity.

optional arguments:
  -h, --help  show this help message and exit
  -e E        The entity name to analyze (must match a file name with the same
              name); no argument: create E-R diagrams for all entities in the
              Generated folder.
  -d          create markdown documentation(s)
  -g          generate png images from PlantUML files

```

### Error messages
Error message| reason
-------------|-------
Entity {entity-name} not found in {path} | The requested entity is not found.
Error loading JSON  {path}: {error}. | The schema file contains in valid JSON syntax. The offending file path and the JSON load error is appended to the message.
Error no file for entity with name {path} found. | A file is expected but missing. The path is given in the error message.
Warning: entity {entity-name} not found as target definition. | There is an incorrect pattern definition; no schema exists for the entity name.
 