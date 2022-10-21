<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:master-data--ConnectedSourceDataJob:1.2.0`

`ConnectedSourceDataJob:1.2.0` offers one new property in the data block, `data.OnIngestionSchemaAuthority`. This property
allows control over the schema authority for the schema `kind`, which is constructed for the created records in the
target data partition. For OSDU standard well-known schemas the value is likely osdu as in
**_osdu_**:wks:master-data--ConnectedSourceDataJob:1.2.0, however, depending on the deployment pattern or usage of
non-wks schemas, this may differ from environment to environment.

It is recommended to populate the value for ConnectedSourceDataJob:1.2.0 and higher.

[Back to TOC](#TOC)

---

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
