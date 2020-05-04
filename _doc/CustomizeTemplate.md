# Customize Entity Schemas from Templates

The [CustomizeTemplate.py](../CustomizeTemplate.py) script takes a template entity 
and an entity name as arguments to copy and customize the respective template 
schemas.

``` shell script
python CustomizeTemplate.py -h
usage: CustomizeTemplate.py [-h] [-e E] [-n N]

Create a customized schema from a template ready to be authored.

optional arguments:
  -h, --help  show this help message and exit
  -e E        The template entity name; one of [ReferenceData, Facility,
              Project, GenericEntity, WorkProductComponent]
  -n N        The name of the new entity in the Authoring folder.

```

Next steps:
1. Replace the `StartHere` property with relevant entity properties - or remove
   The `object` block altogether if no specific properties are required, e.g.
   for reference types.
1. Run the [OsduSchemaComposer.py](OsduSchemaComposer.md) script. Fix any errors 
   if reported.
1. Create documentation and E-R diagrams by [ErAnalyzer.py](ErAnalyzer.md)
1. Add any new entities under the Authoring, Generated and E-R folders to `git`.