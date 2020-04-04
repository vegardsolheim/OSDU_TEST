# OSDU Schema Composition
OSDU standard records require a number of top-level properties, which are mandated by OSDU. 
At the same time it is desirable to restrict the addition of additional properties at the 
top level. The JSON schema does not allow a central definition and their re-use in 
individual schema definitions.

Goals:
* Avoid the repeated definition of standard properties in every concrete schema.
* Enable a standardized schema structure via a template.
* Let the schema author focus on the core properties of the domain object in question.

These goals are achieved by running the [OsduSchemaComposer.py](../OsduSchemaComposer.py) 
script.

```shell script
python OsduSchemaComposer.py -h
usage: OsduSchemaComposer.py [-h] [-e E]

Compose a complete OSDU compliant production schema(s).

optional arguments:
  -h, --help  show this help message and exit
  -e E        The entity name to compose (must match a file name with the same
              name); no argument: generate all schemas

```
# Schema Composition Sequence
![Successful sequence diagram for the script](OsduSchemaComposer.png) 
 