# Consolidation of `pattern` 

## Round 2, November 17, 2020

Object identities are defined by the system property `id`. The value
of `id` is constrained and validated by the Storage Service 
([code location](https://community.opengroup.org/osdu/platform/system/lib/core/os-core-common/-/blob/master/src/main/java/org/opengroup/osdu/core/common/model/storage/validation/ValidationDoc.java#L25)).
Recently it has been agreed to relax part of the regex expression 
carrying the individual business identity. This is tracked in
[Storage issue 26](https://community.opengroup.org/osdu/platform/system/storage/-/issues/26).
The resulting regex string definition for OSDU relationships becomes:

```
   regex string in JSON: "^[\\w\\-\\.]+:[\\w\\-\\.]+\\/[\\w\\-\\.]+:.+:[0-9]*$"
                  regex:  ^[\w\-\.]+:[\w\-\.]+\/[\w\-\.]+:.+:[0-9]*$

   Example OSDU  wks id: {namespace}:{group-type/Entity}:{unique-id}

     regex non-OSDU wks: ^[\w\-\.]+:[\w\-\.]+:.+:[0-9]*$
Example non-OSDU wks id: {namespace}:{entity}:{unique-id}

Individual patterns
              namespace: [\w\-\.]+       alphanumeric _-.
             group-type: [\w\-\.]+       alphanumeric _-.
                 entity: [\w\-\.]+       alphanumeric _-.
              unique-id: .+              any character
         version number: [0-9]*          optional numeric characters
```

A regex can be tried out in https://regex101.com. The example `id`
`namespace:master-data/Basin:Williston:` will match the regex pattern; 
no supplied version number means implicitly the latest version.
`namespace:master-data/Basin:Williston:1605531092` means an explicit
relationship to this particular version.

### srn / namespace
Previously the `id`s were prefixed by `srn:`. This prefix is not 
supported by the Storage Service. The prefix has therefore been removed
to directly use `id`s in relationships. This enables seamless `id` usage 
in queries (Search Service).

### Changes
The consolidation touches virtually every relationship in every schema.

Specifics
* When comparing with R2 the `file/File` relation turned out to be too 
  limiting. Different file formats are expected to be represented by their 
  specific `kind`s. File references have been replaced by
  `file\/[\w\-\.]+` allowing free alphanumeric file type names including
  underscore, dot and dash. This applies to file and artefact relationships, 
  for example 
  [AbstractWPCGroupType.1.0.0.json](../../Authoring/abstract/AbstractWPCGroupType.1.0.0.json)
* The `kind` use the pattern `osdu:wks:EntityType:major.minor.patch`, where 
  `osdu` stands as the schema authority, `wks` for well-known schema (aka 
  canonical schema). `major.minor.patch` represent the semantic version 
  number of the schema. All schemas come with an example for `kind`.
* [AbstractLegalTag](../../Authoring/abstract/AbstractLegalTags.1.0.0.json#L29)
  has a property `status`, which comes with two values `compliant` and 
  `uncompliant`. The values are described in 
  [LegalStatus](../../Authoring/reference-data/LegalStatus.1.0.0.json), 
  however, not defined as a relationship in the OSDU sense. The relationship
  pattern is changed to a simple regex or expression.
* [Collection](../../Authoring/data-collection/DataCollection.1.0.0.json#L13)
  has a property `Resources`, which allows referencing multiple group-types.
  This has be adjusted.
* Adjust the code to validate patterns for incoming Authoring schemas.

## Issue References

1.  regex standardisation with Storage, [issue 119](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/issues/119)
1. `id` format, see [ADR 1](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/core-concepts/docs/-/issues/1)
1. `kind` format, see [ADR](https://gitlab.opengroup.org/osdu/subcommittees/data-def/projects/core-concepts/docs/-/issues/3)

## Decisions May 15, 2020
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