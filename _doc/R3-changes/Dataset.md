[[_TOC_]]

# Dataset

Dataset is the abstraction of all kinds of files, file sets, file collections, and non-file
data sources (not covered as schema definition yet). The group-type `dataset` replaces the
group-type `file`.The following diagram illustrates the current levels of abstraction 
(the separator `.` in the schemas is replaced by `:`):

![Dataset E-R Diagram](./_diagrams/Dataset.png)

## Naming Convention

The naming convention ensures that dataset realizations can be detected at the `kind` level,
i.e., `osdu:wks:dataset/File.WITSML:1.0.0` contains the type name `dataset/File.WITSML`.
The group-type `dataset` indicates that it is a dataset. The individual type name consists 
of multiple parts separated by `.`. The first part of `File.WITSML` is `File` indicating 
that this is a single file to be handled by generic file storage. The second part
`WITSML` provides a hint as to which parser is to be invoked.

# AbstractDataset

All files and file collections include the [AbstractDataset](../../Generated/abstract/AbstractDataset.1.0.0.json). 
It contains one required property `DatasetProperties`, which is declares as an empty object
at this level. Details are added with the dataset specializations.

## AbstractFile

[AbstractFile](../../Generated/abstract/AbstractFile.1.0.0.json)  fills the `DatasetProperties` with
contents, i.e. a single file info block, using 
[AbstractFileSourceInfo](../../Generated/abstract/AbstractFileSourceInfo.1.0.0.json).

## (Single) File Realizations

### File.Generic

A generic single file schema is provided by [File.Generic](../../Generated/dataset/File.Generic.1.0.0.json), 
which reflects a minimal definition. What it really contains is presented in the 
[documentation](../../E-R/dataset/File.Generic.1.0.0.md). An auto-generated example is available 
[here](../../Examples/dataset/File.Generic.1.0.0.json).

The `File.Generic` contents is provided when you create a proposal template and use the 
group-type `dataset/File`, see [File.Generic.1.0.0.xlsx](../../Proposals/dataset/File.Generic.1.0.0.xlsx).

### File.WITSML

A WITSML file example is provided by [File.WITSML](../../Generated/dataset/File.WITSML.1.0.0.json).
At the moment the only extra property is `WITSML_Version`, the rest of the properties are derived from
the `AbstractFile`. See [proposal](../../Proposals/dataset/File.WITSML.1.0.0.xlsx), full 
[documentation](../../E-R/dataset/File.WITSML.1.0.0.md) and auto-generated 
[example](../../Examples/dataset/File.WITSML.1.0.0.json).

### ~~File.SEGY~~

**Deleted:** _To avoid ambiguity between File.SEGY and FileCollection.SEGY, 
File.SEGY is removed. FileCollection.SEGY covers both cases: 
single-file and multi-file SEGY.
The SeismicTraceData entity refers only to FileCollection:SEGY._

~~File.SEGY~~ ~~demonstrates the combination of a single file with 
[AbstractVectorHeaderMapping](../../Generated/abstract/AbstractVectorHeaderMapping.1.0.0.json) 
to support SEG-Y file parsing.~~

### File.CompressedVectorHeaders

This schema is intended to match the capabilities of the original R3 
[File](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/blob/f79489d217dfff784b6f401b8c405d931fa69fc6/E-R/file/File.1.0.0.md) 
schema, previously located in the `file` group.
See [proposal](../../Proposals/dataset/File.CompressedVectorHeaders.1.0.0.xlsx), full 
[documentation](../../E-R/dataset/File.CompressedVectorHeaders.1.0.0.md) and auto-generated 
[example](../../Examples/dataset/File.CompressedVectorHeaders.1.0.0.json).


# AbstractFileCollection

[AbstractFileCollection](../../Generated/abstract/AbstractFileCollection.1.0.0.json)  
fills the `DatasetProperties` with
contents, i.e. an array of file info blocks, using 
[AbstractFileSourceInfo](../../Generated/abstract/AbstractFileSourceInfo.1.0.0.json).

## FileCollection Realizations

### FileCollection.Generic

The most generic definition of a file set or file collection is `FileCollection.Generic`.
What it really contains is presented in the 
[documentation](../../E-R/dataset/FileCollection.Generic.1.0.0.md). An auto-generated example is available 
[here](../../Examples/dataset/FileCollection.Generic.1.0.0.json).

The `FileCollection.Generic` contents is provided when you create a proposal template and use the 
group-type `dataset/FileCollection`, see [FileCollection.Generic.1.0.0.xlsx](../../Proposals/dataset/FileCollection.Generic.1.0.0.xlsx).

### FileCollection.SEGY

`FileCollection.SEGY` represents a  file collection or file set representing e.g. tape reels. it includes 
[AbstractVectorHeaderMapping](../../Generated/abstract/AbstractVectorHeaderMapping.1.0.0.json) 
to support SEG-Y file parsing. See [proposal](../../Proposals/dataset/FileCollection.SEGY.1.0.0.xlsx), full 
[documentation](../../E-R/dataset/FileCollection.SEGY.1.0.0.md) and auto-generated 
[example](../../Examples/dataset/FileCollection.SEGY.1.0.0.json).


# Usage

Datasets are used where file types were used before, specifically in
* all work-product-component group-type schemas via the 
  [AbstractWPCGroupType.1.0.0](../../Authoring/abstract/AbstractWPCGroupType.1.0.0.json): 
  * property `DatasetIDs` ([link](../../Authoring/abstract/AbstractWPCGroupType.1.0.0.json#L8)), 
    an array of ID references to any kind of 
    [dataset](../../E-R/dataset), and
  * property `Artefacts[].ResourceID` 
    ([link](../../Authoring/abstract/AbstractWPCGroupType.1.0.0.json#L32))
    
* [SeismicTraceData.1.0.0](../../Authoring/work-product-component/SeismicTraceData.1.0.0.json) via
  the property `TraceRelationFileID` 
  ([link](../../Authoring/work-product-component/SeismicTraceData.1.0.0.json#L208))
  
* The [Manifest.1.0.0](../../Authoring/manifest/Manifest.1.0.0.json) can include 
  * work-product-component types, which in turn  refer to datasets as described above. The minimal
    schema definition is provided by 
    [GenericWorkProductComponent](../../Authoring/manifest/GenericWorkProductComponent.1.0.0.json),
    which includes 
    [AbstractWPCGroupType.1.0.0](../../Authoring/abstract/AbstractWPCGroupType.1.0.0.json).
  * dataset types if passed together with the manifest. The minimal schema definition is provided by
    [GenericDataset.1.0.0](../../Authoring/manifest/GenericDataset.1.0.0.json).
