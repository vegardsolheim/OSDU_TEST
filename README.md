# Open Subsurface Data Universe JSON Schemas

Used to maintain the OSDU resorce type schemas.

## The repository has the following structure

1. **Soon to be deleted:**  [R2](./R2), the R2 legacy schema definitions, input to the 
   [R2Converter](./R2Converter.py) script to populate the schema editing area 
   [Authoring](./Authoring).
1. **[Templates](./Templates)** contain template schemas, which can be used to start
   new entity schemas.
1. **Main [Authoring](./Authoring) area.:** Schema creation and editing happens here.
1. **The consumption area** containing the [Generated](./Generated), final schemas. 
   This area is populated by [OSDUSchemaComposer](./OsduSchemaComposer.py), more details
   in this [documentation](./_doc/OsduSchemaComposer.md).
 