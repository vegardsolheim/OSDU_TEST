# Templates

This section of the repository contains:
1. **Starter kits** for authoring entity schemas. These are used by the 
   [CustomizeTemplate.py](../_doc/CustomizeTemplate.md) 
   convenience script - or to copy the required template and place it in the 
   respective [Authoring](../Authoring) sub-folders.   
   1. for `master-data` types
      * entities based on facilities [Facility](./master-data/Facility.json)
      * entities based on projects [Project](./master-data/Project.json)
      * generic entities without composition [GenericEntity](master-data/GenericEntity.json)
   1. for `reference-data` types
      * entities based on reference types [ReferenceData](./reference-data/ReferenceData.json)
   1. for `work-product-components` types
      * entities based on [work-product-component](./work-product-component/WorkProductComponent.json)
 1. **Script Resources**: The definition of the main entity properties, which _all_ entities must carry. These shared
    properties are defined in [AbstractResource.json](_TemplatesUsedByScripts/AbstractResource.json)
    [Relationships from base properties](./_doc/AbstractResource.md)
 
 Once the starter kit entities are customized the consumable schema in the `Generated` folder can be 
 generated. Here the process involving the [OsduSchemaComposer](../_doc/OsduSchemaComposer.md):
      
 ![From template to entity](./_doc/Template.png) 
 
 