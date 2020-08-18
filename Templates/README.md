# Templates

This section of the repository contains:
1. **Starter kits** for authoring entity schemas. These are used by the 
   [CustomizeTemplate.py](../_doc/CustomizeTemplate.md) 
   convenience script - or to copy the required template and place it in the 
   respective [Authoring](../Authoring) sub-folders.   
   1. for `master-data` types
      * entities based on facilities [Facility](master-data/Facility.1.0.0.json)
      * entities based on projects [Project](master-data/Project.1.0.0.json)
      * generic entities without composition [GenericEntity](master-data/GenericEntity.1.0.0.json)
   1. for `reference-data` types
      * entities based on reference types [ReferenceData](reference-data/ReferenceData.1.0.0.json)
   1. for `work-product-components` types
      * entities based on [work-product-component](work-product-component/WorkProductComponent.1.0.0.json)
 1. **Script Resources**: The definition of the main entity properties, which _all_ entities must carry. These shared
    properties are defined in [SystemProperties.json](_TemplatesUsedByScripts/SystemProperties.json)
    [Relationships from system properties](./_doc/SystemProperties.md)
 
 Once the starter kit entities are customized the consumable schema in the `Generated` folder can be 
 generated. Here the process involving the [OsduSchemaComposer](../_doc/OsduSchemaComposer.md):
      
 ![From template to entity](./_doc/Template.png) 
 
 