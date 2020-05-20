# OSDU Schema Composition
OSDU standard records require a number of top-level properties, which are mandated by OSDU. 
At the same time it is desirable to restrict the addition of additional properties at the 
top level. The JSON schema does not allow a central definition and their re-use in 
individual schema definitions.

Goals:
* Avoid the repeated definition of standard properties in every concrete schema.
* Enable a standardized schema structure via a template.
* Let the schema author focus on the core properties of the domain object in question.
* Minimal quality enforcement
  * Check referential integrity of `$ref` definitions and stop. 
  * Check presence of top-level title, description properties

These goals are achieved by running the [OsduSchemaComposer.py](../OsduSchemaComposer.py) 
script. 

If the script completes without serious errors, the documentation and E-R 
diagrams can be updated by running the [ErAnalyzer.py](ErAnalyzer.md) script.

Finally, add any new entities created in Authoring, Generated and E-R folders to
`git`.

```shell script
python OsduSchemaComposer.py -h
usage: OsduSchemaComposer.py [-h] [-e E]

Compose a complete OSDU compliant production schema(s).

optional arguments:
  -h, --help  show this help message and exit
  -e E        The entity name to compose (must match a file name with the same
              name); no argument: generate all schemas

```

### Error messages
Error message| reason
-------------|-------
Error loading JSON  {path}: {error}. | The schema file contains in valid JSON syntax. The offending file path and the JSON load error is appended to the message.
Unexpected schema id: {$id}. | The `$id` could not be decoded to derive group-type, entity name and version. The `$d` is given in the error message.
Invalid group-type {group-type} for {entity}. | The group-type is not one of the OSDU standard group-types. Incorrect group-type and entity name are given.
Invalid version {version} for {entity}. | The version number is not a number. Incorrect version and entity name are given.
Invalid entity type schema in {path}. | The `$id` is missing or the schema is not a JSON dictionary. The path is given.
Essential properties are missing in the schema. | One or more of the following properties are missing group-type, entity, version (from `$id`), title, description.
Unexpected schema error: {error} | Expected dictionary key not present; the missing key is reported.
Error no file for entity with name {path} found. | A file is expected but missing. The path is given in the error message.
Error no file for template {path} found. | A file for a schema template is not found. The path is given in the error message.
Incorrect schema reference format: {path} | The version of the $ref target schema is not a number.

# Schema Composition Sequence
![Successful sequence diagram for the script](OsduSchemaComposer.png) 
 