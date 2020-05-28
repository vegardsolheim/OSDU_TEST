# Consolidation of `pattern`

### Decisions May 15, 2020
1. Use the same pattern for `File` references
   * Updated 
   [AbstractWPCGroupType](../../Authoring/abstract/AbstractWPCGroupType.1.0.0.json)
   * Updated 
   [SeismicTraceData](../../Authoring/work-product-component/SeismicTraceData.1.0.0.json)
1. Separator symbols
   1. The colon `:` is used as separator between 
      * srn and <namespace>;
      * entity name and entity unique ID;
      * entity unique ID and version.
   1. the forward slash `/` is used as a separator between 
      * group-type and entity name.
1. Change `srn:` prefix to `^srn:<namespace>:`, where namespace is to be 
   adjusted on deployment. The symbol `^` is prefixed to prevent any invalid
   characters before `srn`. The change from `srn:` to `urn:` is postponed 
   until the urn is formally registered.
1. Pattern fragment for 
   * **group-type**: `[A-Za-z-]+` meaning one or many standard ASCII alpha characters,
     upper and lower case, optionally hyphen(s) allowed.
   * **entity**: `[A-Za-z0-9]+` meaning one or many standard ASCII alpha-numeric characters,
     upper and lower case, **no** hyphen.
   * **uniqueID**: `[^:]+` meaning any character except `:`.
1. Entity `ID` values should be constrained by a pattern similar to entity 
   references. `ID` does not contain the version number because this is carried
   separately by `Version`.
   * `^srn:<namespace>:<group-type>\/<individual-type:[^:]+`
1. Patterns use regex expressions in ECMA-262 (JavaScript) standard.
   1. Required forward slash `/` characters must be escaped, i.e. `\/`.
   1. Logical OR group expressions must be enclosed with round brackets 
      `(option1|option2)` and not as in R2 using square brackets
      `[option1|option2]`.
   1. Examples:
       * `^srn:<namespace>:<group-type>\/<individual-type>:[^:]+:[0-9]+$` - for
          references including specific version numbers.
       * `^srn:<namespace>:<group-type>\/<individual-type>:[^:]+:[0-9]*$` - for
          references allowing undefined version numbers, i.e. 
          implicitly referring to the latest version. The last `:` 
          separator at the end is required.
1. UniqueID (and general group-type, entity name) constraints:
   * Any characters are allowed except separator symbol `:`.
1. Disallow any characters before (symbol `^`) and at the end (symbol `$`)
   of a pattern constrained string.