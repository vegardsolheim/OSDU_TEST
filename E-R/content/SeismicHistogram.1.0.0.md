<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# SeismicHistogram [Status: Accepted]
A content record related to a SeismicTraceData or SeismicFieldTraceData record containing a statistical summary and one or more histograms.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:content--SeismicHistogram:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M18, tag v0.21.0
* Link to &rarr; Proposal workbook [SeismicHistogram.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/content/SeismicHistogram.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema SeismicHistogram.1.0.0.json](../../Authoring/content/SeismicHistogram.1.0.0.json)
* Link to &rarr; [Generated Schema SeismicHistogram.1.0.0.json](../../Generated/content/SeismicHistogram.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource SeismicHistogram.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/content/SeismicHistogram.1.0.0.json)
* Link to &rarr; [Example Record SeismicHistogram.1.0.0.json](../../Examples/content/SeismicHistogram.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: Seismic Manifest Loading](../../Examples/WorkedExamples/SeismicLoadingManifests/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams SeismicHistogram


## Outgoing Relationships for SeismicHistogram

![SeismicHistogram](../_diagrams/content/SeismicHistogram.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## SeismicHistogram Referenced by other Entities

![SeismicHistogram](../_diagrams/content/SeismicHistogram.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# SeismicHistogram Properties

## 1. Table of SeismicHistogram Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|SchemaKind|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|string|required|Schema Kind|The schema id, aka. Kind, which this record is conforming to.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osd:wks:content--SomeExampleContent:1.0.0|
|Name|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|string|optional|Name|The name of this record.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Description|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|string|optional|Description|A description or remark about this content record.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_ExtensionProperties_|_[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)_|_object_|_optional_|_Extension Properties_|_The standard OSDU extension point for customizations. It is good practice to declare the schema fragment kind(s) for the extension(s) in the object._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ExtensionProperties|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|object|optional|Extension Properties|The standard OSDU extension point for customizations. It is good practice to declare the schema fragment kind(s) for the extension(s) in the object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 2. Table of SeismicHistogram Data Properties, Section SeismicHistogram

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|SeismicRecordID<br> &rarr; [SeismicTraceData](../work-product-component/SeismicTraceData.1.5.1.md)<br> &rarr; [SeismicFieldTraceData](../work-product-component/SeismicFieldTraceData.1.1.0.md)| |string|optional|Seismic Record ID|A reference back to the SeismicTracData or SeismicFieldTraceData record, from which the summary and histogram are computed.|<code>^[\w\-\.]+:(work-product-component\-\-SeismicTraceData&#124;work-product-component\-\-SeismicFieldTraceData):[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [SeismicTraceData](../work-product-component/SeismicTraceData.1.5.1.md) &rarr; [SeismicFieldTraceData](../work-product-component/SeismicFieldTraceData.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:work-product-component--SeismicTraceData:ST0202R08-time-volume:|
|RangeAmplitudeMin| |number|optional|Range Amplitude Minimum|The minimum value of the trace dataset's amplitude range.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|-32076.25|
|RangeAmplitudeMean| |number|optional|Range Amplitude Mean|The mean value of the trace dataset's amplitude range.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|0.000205|
|RangeAmplitudeMax| |number|optional|Range Amplitude Maximum|The maximum value of the trace dataset's amplitude range.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|32022.96|
|RangeAmplitudeRMS| |number|optional|Range Amplitude RMS|The RMS value of a set of values is the square root of the arithmetic mean of the squares of the values, or the square of the function that defines the continuous-time waveform|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|16035.45|
|AmplitudeUnitOfMeasureID<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Amplitude Unit of Measure ID|The id of the Unit of Measure for RangeAmplitudeMin, RangeAmplitudeMean, RangeAmplitudeMax.|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitOfMeasure:Euc:|
|TraceCountBinGrid| |integer|optional|Trace Count Bin Grid|For 3D datasets, the theoretical maximum number of traces in the bin grid, i.e., crossline trace count * inline trace count. Not required for 2D datasets.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|232925|
|TraceCountFileCollection| |integer|optional|Trace Count File Collection|The actual count of traces in the file collection, TraceCountFileCollection <= TraceCountBinGrid.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|231839|
|TraceCountLive| |integer|optional|Trace Count Live|The count of traces, which are not null, dummy or dead.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|231762|
|_Histograms[]_| |_object_|_optional_|_Histogram_|_One or more histograms associated with the trace data amplitude distribution. Fragment Description: The histogram associated with the trace data amplitude distribution._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|Histograms[].Name| |string|optional|Name|Optional name of this histogram.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|32 bin histogram|
|Histograms[].Description| |string|optional|Description|An optional description or remark about this histogram.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Histograms[].BucketMin| |number|optional|Bucket Minimum|The minimum bucket value of the trace dataset's histogram. The difference between BucketMin and BucketMax is BucketCount*BucketSize.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|-32076.25|
|Histograms[].BucketMax| |number|optional|Bucket Maximum|The minimum bucket value of the trace dataset's histogram. The difference between BucketMin and BucketMax is BucketCount*BucketSize.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|32022.96|
|Histograms[].BucketSize| |number|optional|Bucket Size|The size of a bucket/bin in trace amplitude.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|15.65|
|Histograms[].BucketCount| |integer|optional|Bucket Count|The number of buckets/bins in this histogram.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|32|
|Histograms[].Buckets[]| |number|optional|Buckets|The array of sample counts per bucket.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|[0, 1, 0, 0, 0, 3, 3, 2, 5, 3, 8, 15, 47, 64, 76, 89, 102, 170, 130, 91, 80, 67, 45, 31, 17, 9, 4, 5, 3, 1, 0, 1]|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# About the Report

The report presents the un-wrapped schema, i.e. any schema fragment inclusions are chased and included. The nested structure of the schema is represented by a "." notation. Example:
```
{
  "PropertyBlock": {
    "NestedProperty": "Value"
  }
}
```
This results into the "Cumulative Name" `PropertyBlock.NestedProperty`.
The documentation of the `PropertyBlock` object will appear in _italic_.

DEPRECATED properties or sub-structures are marked with ~~strike through text~~.

Arrays are indicated in "Cumulative Name" by `[]`.

In some places the schema uses the `oneOf` JSON schema keyword. The array members represent schema options or alternatives. Only one option is realized in a specific record. For the documentation the alternatives are listed in the "Parent Type" column with the `oneOf[n]` label; "n" represents the running number of the option in the `oneOf` array.


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)

# Copyright Notice
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._