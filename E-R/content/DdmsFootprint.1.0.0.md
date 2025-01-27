<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Ddms Footprint [Status: Pending]
A content schema defining which group-type--EntityType a given DDMS instance can serve.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:content--DdmsFootprint:1.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M25.4, tag v0.28.4
* Link to &rarr; Proposal workbook [DdmsFootprint.1.0.0.xlsx](../../Proposals/content/DdmsFootprint.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema DdmsFootprint.1.0.0.json](../../Authoring/content/DdmsFootprint.1.0.0.json)
* Link to &rarr; [Generated Schema DdmsFootprint.1.0.0.json](../../Generated/content/DdmsFootprint.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource DdmsFootprint.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/content/DdmsFootprint.1.0.0.json)
* Link to &rarr; [Example Record DdmsFootprint.1.0.0.json](../../Examples/content/DdmsFootprint.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: Capabilities of DDMSs](../../Examples/WorkedExamples/Capabilities/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Ddms Footprint


## Outgoing Relationships for Ddms Footprint

![Ddms Footprint](../_diagrams/content/DdmsFootprint.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Ddms Footprint Referenced by other Entities

![Ddms Footprint](../_diagrams/content/DdmsFootprint.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Ddms Footprint Properties

## 1. Table of Ddms Footprint Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|SchemaKind|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|string|required|Schema Kind|The schema id, aka. Kind, which this record is conforming to.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osd:wks:content--SomeExampleContent:1.0.0|
|Name|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|string|optional|Name|The name of this record.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Description|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|string|optional|Description|A description or remark about this content record.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_ExtensionProperties_|_[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)_|_object_|_optional_|_Extension Properties_|_The standard OSDU extension point for customizations. It is good practice to declare the schema fragment kind(s) for the extension(s) in the object._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ExtensionProperties|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|object|optional|Extension Properties|The standard OSDU extension point for customizations. It is good practice to declare the schema fragment kind(s) for the extension(s) in the object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 2. Table of Ddms Footprint Data Properties, Section DdmsFootprint

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|DdmsVersion| |string|optional|DDMS Version|The version number this footprint belongs to, typically an API version.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|DDMS Version 1.1|
|DocumentationURL| |string|optional|Documentation URL|The URL to the DDMS documentation.|(No pattern)|uri|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|https://community.opengroup.org/osdu/platform/domain-data-mgmt-services/reservoir/home/-/blob/main/README.md|
|_CoveredItems[]_| |_object_|_optional_|_CoveredItem_|_The data footprint of the DDMS. Fragment Description: One group-type--EntityType 'catalog' item handled by the DDMS_|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_[{"WKS": "osdu:wks:work-product-component--Activity:1.", "ContentTypes": ["resqml20.obj_Activity", "eml23.Activity"]}, {"WKS": "osdu:wks:master-data--ActivityTemplate:1.", "ContentTypes": ["resqml20.obj_ActivityTemplate", "eml23.ActivityTemplate"]}]_|
|CoveredItems[].WKS| |string|required|Well-Known-Schema|The well-known schema expressed as `authority:wks:group-type--EntityType:N.M.`, where the major version number N and minor M are optional. This way DDMSs can express minimum required major and minor version numbers for a given DDMS instance. If no major version N is specified, the DDMS is insensitive to schema versions.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:group-type--EntityName:2.|
|CoveredItems[].ContentTypes[]| |string|optional|Content Types|The content types or schemas served by the DDMS, which are associated with the OSDU well-known schema WKS.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_AuthorityToContentTypes[]_| |_object_|_optional_|_AuthorityItem_|_An optional association of governing authorities to content types. Fragment Description: Additional documentation based on the schema authority for the DDMS content._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_[{"Authority": "Energistics RESQML", "Description": "RESQML 2.0.1", "AuthorityURL": "https://docs.energistics.org/#RESQML/RESQML_TOPICS/RESQML-000-000-titlepage.html", "ContentTypeURLs": [{"ContentType": "resqml20.obj_Activity", "URL": "https://docs.energistics.org/#RESQML/RESQML_TOPICS/RESQML-500-292-0-R-sv2010.html"}, {"ContentType": "resqml20.obj_ActivityTemplate", "URL": "https://docs.energistics.org/#RESQML/RESQML_TOPICS/RESQML-500-293-0-R-sv2010.html"}]}, {"Authority": "Energistics EML", "Description": "EML 2.3, not published yet", "ContentTypeURLs": [{"ContentType": "eml23.Activity"}, {"ContentType": "eml23.ActivityTemplate"}]}]_|
|AuthorityToContentTypes[].Authority| |string|required|Authority|The authority governing the content types.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|AuthorityToContentTypes[].Description| |string|optional|Description|Optional description for the authority.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|AuthorityToContentTypes[].AuthorityURL| |string|optional|Authority URL|An optional URL providing additional information or context about the authority.|(No pattern)|uri|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_AuthorityToContentTypes[].ContentTypeURLs[]_| |_object_|_optional_|_ContentTypeURL_|_The array of content type-documentation URL pairs for schemas served by the DDMS, governed by the Authority. The association to OSDU well-known schemas WKS is done via CoveredItems[]. Fragment Description: A DDMS content type paired with a URL for further documentation._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|AuthorityToContentTypes[].ContentTypeURLs[].ContentType| |string|required|Content Type|The content type or schema served by the DDMS.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|AuthorityToContentTypes[].ContentTypeURLs[].URL| |string|optional|URL|An optional URL to provide more documentation about the content type.|(No pattern)|uri|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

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
_**Copyright 2025, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._