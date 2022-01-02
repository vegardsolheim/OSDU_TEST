# SystemProperties

## Changes
### Rename
1. This [template](../../Authoring/abstract/AbstractSystemProperties.1.0.0.json)
was previously called `AbstractResource`. 
1. The `PersistableReferences` array is renamed to `meta`.


### Style
* All system properties are camelCased. This includes the `"data"` tag. 
  This includes changing the property names in  
  * [AbstractAccessControlList](../../Authoring/abstract/AbstractAccessControlList.1.0.0.json)
  * [AbstractLegalParentList](../../Authoring/abstract/AbstractLegalParentList.1.0.0.json)
  * [AbstractLegalTags](../../Authoring/abstract/AbstractLegalTags.1.0.0.json)
  * [AbstractMetaItem](../../Authoring/abstract/AbstractMetaItem.1.0.0.json)
* Data property names in OSDU schemas stay PascalCased.

### Script
The script picks up the [AbstractSystemProperties.json](../../Authoring/abstract/AbstractSystemProperties.1.0.0.json).

Storable entities are constructed by a [reduced template](../../Templates/_TemplatesUsedByScripts/Template.json).