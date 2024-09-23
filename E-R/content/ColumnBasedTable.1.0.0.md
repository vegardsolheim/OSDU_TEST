<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# ColumnBasedTable [Status: Pending]
Content schema for a generic, column based table.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:content--ColumnBasedTable:1.0.0`
* Schema status: DEVELOPMENT
* First deployed with milestone M25.1, tag v0.28.1
* **Superseded by** &rarr; [`osdu:wks:work-product-component--ColumnBasedTable:1.0.0`](../work-product-component/ColumnBasedTable.1.0.0.md); **latest version**  &rarr; [`osdu:wks:work-product-component--ColumnBasedTable:1.3.0`](../work-product-component/ColumnBasedTable.1.3.0.md)
* Link to &rarr; Proposal workbook [ColumnBasedTable.1.0.0.xlsx](../../Proposals/content/ColumnBasedTable.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema ColumnBasedTable.1.0.0.json](../../Authoring/content/ColumnBasedTable.1.0.0.json)
* Link to &rarr; [Generated Schema ColumnBasedTable.1.0.0.json](../../Generated/content/ColumnBasedTable.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource ColumnBasedTable.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/content/ColumnBasedTable.1.0.0.json)
* Link to &rarr; [Example Record ColumnBasedTable.1.0.0.json](../../Examples/content/ColumnBasedTable.1.0.0.json) **Note:** this is auto-generated and not intended to be meaningful from a domain perspective.
* Link to worked examples in context &rarr; [Topic: content--ColumnBasedTable](../../Examples/WorkedExamples/Reservoir%20Data/Content-ColumnBasedTable/README.md)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams ColumnBasedTable


## Outgoing Relationships for ColumnBasedTable

![ColumnBasedTable](../_diagrams/content/ColumnBasedTable.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## ColumnBasedTable Referenced by other Entities

![ColumnBasedTable](../_diagrams/content/ColumnBasedTable.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# ColumnBasedTable Properties

## 1. Table of ColumnBasedTable Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|SchemaKind|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|string|required|Schema Kind|The schema id, aka. Kind, which this record is conforming to.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osd:wks:content--SomeExampleContent:1.0.0|
|Name|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|string|optional|Name|The name of this record.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Description|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|string|optional|Description|A description or remark about this content record.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_ExtensionProperties_|_[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)_|_object_|_optional_|_Extension Properties_|_The standard OSDU extension point for customizations. It is good practice to declare the schema fragment kind(s) for the extension(s) in the object._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ExtensionProperties|[AbstractContent.1.0.0](../abstract/AbstractContent.1.0.0.md)|object|optional|Extension Properties|The standard OSDU extension point for customizations. It is good practice to declare the schema fragment kind(s) for the extension(s) in the object.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 2. Table of ColumnBasedTable Data Properties, Section ColumnBasedTable

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ColumnBasedTableTemplateID<br> &rarr; [ColumnBasedTableTemplate](../master-data/ColumnBasedTableTemplate.1.0.0.md)| |string|optional|ID of the column based table template used|Optional relationship to a ColumnBasedTableTemplate record, which defines the KeyColumn and Column definitions. Some columns defined in the template may be omitted if not contained in the ColumnValues, but the ones used must be exactly identical to the template's column definitions. If the ColumnBasedTableTemplateID is populated, the ColumnBasedTableType is expected to be ColumnBasedTableTemplateControlled.|<code>^[\w\-\.]+:master-data\-\-ColumnBasedTableTemplate:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ColumnBasedTableTemplate](../master-data/ColumnBasedTableTemplate.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ColumnBasedTableType<br> &rarr; [ColumnBasedTableType](../reference-data/ColumnBasedTableType.1.1.0.md)| |string|optional|The type of the column based table|Quickly indicate the type of the column based table (KrPc, PVT, Facies, ...) and its standard columns definition. It is supposed to be used when you don't use KeyColumns neither Columns as attributes of this WPC.|<code>^[\w\-\.]+:reference-data\-\-ColumnBasedTableType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [ColumnBasedTableType](../reference-data/ColumnBasedTableType.1.1.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--ColumnBasedTableType:ColumnBasedTableTemplateControlled:|
|_KeyColumns[]_|_[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)_|_object_|_optional_|_AbstractReferencePropertyType_|_A column whose values are considered as keys/indices. Do not use this attribute if you want to follow a given ColumnBasedTableType. Fragment Description: The purpose of this schema is best understood in the context of a columnar dataset: the AbstractReferencePropertyType describes a column in a columnar dataset by declaring its value type (number, string), a UnitQuantity if the value type is a number, a kind if the string value is actually a relationship to a e.g. reference-data type._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|KeyColumns[].ValueType|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Value Type|The type of value to expect for this reference property, either "number" (floating point number), "integer",  "string", or "boolean".|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|string|
|KeyColumns[].ValueCount|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|integer|optional|Value Count|The number of values in a tuple, e.g. For coordinates. The default is 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|
|KeyColumns[].UnitOfMeasureID<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Unit of Measure ID|Only populated of the ValueType is "number". It holds the UnitOfMeasure associated with this reference property type. It is a relationship to a UnitOfMeasure record. If the UnitQuantityID and/or PropertyType.PropertyTypeID are populated in addition to UnitOfMeasureID, the referenced records must finally share the same dimension code. See Schema Usage Guide 'Unit of Measure Foundation'.|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitOfMeasure:dega:|
|KeyColumns[].UnitQuantityID<br> &rarr; [UnitQuantity](../reference-data/UnitQuantity.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Unit Quantity ID|Only populated of the ValueType is "number". It holds the UnitQuantity associated with this reference property type. It is a relationship to UnitQuantity record.|<code>^[\w\-\.]+:reference-data\-\-UnitQuantity:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitQuantity](../reference-data/UnitQuantity.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitQuantity:plane%20angle:|
|_KeyColumns[].PropertyType_|_[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)_|_object_|_optional_|_AbstractPropertyType_|_It holds the PropertyType associated with this reference property type, further defining the semantics of the value. It contains a relationship to PropertyType record and its (de-normalized) name. String or number values can represent e.g. A date or a time by referring to the respective PropertyType record id. Fragment Description: A nested object holding the relationship to a PropertyType by id (uuid) and a derived, human-readable name._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|KeyColumns[].PropertyType.PropertyTypeID<br> &rarr; [PropertyType](../reference-data/PropertyType.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Property Type ID|The relationship to the PropertyType reference data item, typically containing an Energistics PWLS 3 uuid. For better traceability and usability the property name is to be populated in the Name property.|<code>^[\w\-\.]+:reference-data\-\-PropertyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PropertyType](../reference-data/PropertyType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PropertyType:ace68d4c-7400-431d-9a33-0541b8bfc4b4:|
|KeyColumns[].PropertyType.Name|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Name|The name of the PropertyType, de-normalized, derived from the record referenced in PropertyTypeID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "PropertyTypeID", "TargetPropertyName": "Name"}|(No natural key)|dip azimuth|
|KeyColumns[].RelationshipTargetKind|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Relationship Target Kind|Only populated if ValueType=="string" and the values are expected to represent record ids, e.g. to a reference-data type, then this value holds the kind (optionally without the semantic version number).|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:([0-9]+)?(\.)?([0-9]+)?(\.)?([0-9]+)?$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--UnitOfMeasure:|
|_KeyColumns[].FacetIDs[]_|_[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)_|_object_|_optional_|_AbstractFacet_|_Ordered array with: FacetType, FacetRole, both calling specific references  FacetType: Enumerations of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).   FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types. Fragment Description: A tuple FacetType, FacetRole, both calling specific references  FacetType: Enumeration of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).   FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|KeyColumns[].FacetIDs[].FacetTypeID<br> &rarr; [FacetType](../reference-data/FacetType.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)|string|required|Facet Type ID|FacetType: An 'enumeration' of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).|<code>^[\w\-\.]+:reference-data\-\-FacetType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetType](../reference-data/FacetType.1.0.0.md)|json-pointer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|KeyColumns[].FacetIDs[].FacetRoleID<br> &rarr; [FacetRole](../reference-data/FacetRole.1.1.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)|string|required|Facet Role ID|Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types.|<code>^[\w\-\.]+:reference-data\-\-FacetRole:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetRole](../reference-data/FacetRole.1.1.0.md)|json-pointer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|KeyColumns[].ColumnName|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Column Name|When describing a table column, e.g., in an associated dataset, this optional property allows the association of the record column definition(s) to dataset table column(s).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Dip|
|_Columns[]_|_[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)_|_object_|_optional_|_AbstractReferencePropertyType_|_A common column storing values of a particular property kind. Do not use this attribute if you want to follow a given ColumnBasedTableType. Fragment Description: The purpose of this schema is best understood in the context of a columnar dataset: the AbstractReferencePropertyType describes a column in a columnar dataset by declaring its value type (number, string), a UnitQuantity if the value type is a number, a kind if the string value is actually a relationship to a e.g. reference-data type._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|Columns[].ValueType|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Value Type|The type of value to expect for this reference property, either "number" (floating point number), "integer",  "string", or "boolean".|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|string|
|Columns[].ValueCount|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|integer|optional|Value Count|The number of values in a tuple, e.g. For coordinates. The default is 1.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|
|Columns[].UnitOfMeasureID<br> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Unit of Measure ID|Only populated of the ValueType is "number". It holds the UnitOfMeasure associated with this reference property type. It is a relationship to a UnitOfMeasure record. If the UnitQuantityID and/or PropertyType.PropertyTypeID are populated in addition to UnitOfMeasureID, the referenced records must finally share the same dimension code. See Schema Usage Guide 'Unit of Measure Foundation'.|<code>^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitOfMeasure:dega:|
|Columns[].UnitQuantityID<br> &rarr; [UnitQuantity](../reference-data/UnitQuantity.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Unit Quantity ID|Only populated of the ValueType is "number". It holds the UnitQuantity associated with this reference property type. It is a relationship to UnitQuantity record.|<code>^[\w\-\.]+:reference-data\-\-UnitQuantity:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [UnitQuantity](../reference-data/UnitQuantity.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--UnitQuantity:plane%20angle:|
|_Columns[].PropertyType_|_[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)_|_object_|_optional_|_AbstractPropertyType_|_It holds the PropertyType associated with this reference property type, further defining the semantics of the value. It contains a relationship to PropertyType record and its (de-normalized) name. String or number values can represent e.g. A date or a time by referring to the respective PropertyType record id. Fragment Description: A nested object holding the relationship to a PropertyType by id (uuid) and a derived, human-readable name._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_(No indexing hint)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|Columns[].PropertyType.PropertyTypeID<br> &rarr; [PropertyType](../reference-data/PropertyType.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Property Type ID|The relationship to the PropertyType reference data item, typically containing an Energistics PWLS 3 uuid. For better traceability and usability the property name is to be populated in the Name property.|<code>^[\w\-\.]+:reference-data\-\-PropertyType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [PropertyType](../reference-data/PropertyType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--PropertyType:ace68d4c-7400-431d-9a33-0541b8bfc4b4:|
|Columns[].PropertyType.Name|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractPropertyType.1.0.0](../abstract/AbstractPropertyType.1.0.0.md)|string|optional|Name|The name of the PropertyType, de-normalized, derived from the record referenced in PropertyTypeID.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|{"RelationshipPropertyName": "PropertyTypeID", "TargetPropertyName": "Name"}|(No natural key)|dip azimuth|
|Columns[].RelationshipTargetKind|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Relationship Target Kind|Only populated if ValueType=="string" and the values are expected to represent record ids, e.g. to a reference-data type, then this value holds the kind (optionally without the semantic version number).|<code>^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:([0-9]+)?(\.)?([0-9]+)?(\.)?([0-9]+)?$</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|osdu:wks:reference-data--UnitOfMeasure:|
|_Columns[].FacetIDs[]_|_[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)_|_object_|_optional_|_AbstractFacet_|_Ordered array with: FacetType, FacetRole, both calling specific references  FacetType: Enumerations of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).   FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types. Fragment Description: A tuple FacetType, FacetRole, both calling specific references  FacetType: Enumeration of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).   FacetRole: Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|Columns[].FacetIDs[].FacetTypeID<br> &rarr; [FacetType](../reference-data/FacetType.1.0.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)|string|required|Facet Type ID|FacetType: An 'enumeration' of the type of additional context about the nature of a property type (it may include conditions, direction, qualifiers, or statistics).|<code>^[\w\-\.]+:reference-data\-\-FacetType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetType](../reference-data/FacetType.1.0.0.md)|json-pointer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Columns[].FacetIDs[].FacetRoleID<br> &rarr; [FacetRole](../reference-data/FacetRole.1.1.0.md)|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md) [AbstractFacet.1.0.0](../abstract/AbstractFacet.1.0.0.md)|string|required|Facet Role ID|Additional context about the nature of a property type. The purpose of such attribute is to minimize the need to create specialized property types by mutualizing some well known qualifiers such as "maximum", "minimum" which apply to a lot of different property types.|<code>^[\w\-\.]+:reference-data\-\-FacetRole:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [FacetRole](../reference-data/FacetRole.1.1.0.md)|json-pointer|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|Columns[].ColumnName|[AbstractReferencePropertyType.1.2.0](../abstract/AbstractReferencePropertyType.1.2.0.md)|string|optional|Column Name|When describing a table column, e.g., in an associated dataset, this optional property allows the association of the record column definition(s) to dataset table column(s).|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|Dip|
|ColumnSize| |integer|optional|Size of columns|The count of elements in each column, i.e. the number of rows in the ColumnBasedTable. All columns must have the same size, with absent values being declared as null.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|7|
|_ColumnsOfValues[]_|_[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[0] [AbstractNumberArray.1.0.0](../abstract/AbstractNumberArray.1.0.0.md)_|_object_|_optional_|_AbstractNumberArray_|_An array of columns with homogeneous, nullable value types. Fragment Description: A single array of values. Array values have to be nullable, i.e., support null as absent value and conform to a (mandatory) ValueType, which is specified by a oneOf schema fragment Fragment Description: A schema fragment for an array of floating point numbers (IEEE 754 compatible, supporting NaN and +Infinity and -Infinity, as well as absent values (nullable floating point)"._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ColumnsOfValues[].ValueType|[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[0] [AbstractNumberArray.1.0.0](../abstract/AbstractNumberArray.1.0.0.md)|enum string|required|Value Type|The type discriminator in the AbstractColumnValues structure.|<code>NullableFloatArray</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NullableFloatArray|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 3. Table of ColumnBasedTable Data Properties, Section Float Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ColumnsOfValues[].Floats[]|[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[0] [AbstractNumberArray.1.0.0](../abstract/AbstractNumberArray.1.0.0.md) anyOf[0]|number|optional|Float Value|An array of IEEE 754 floating point numbers, supporting also absent (nullable floating point numbers). Fragment Description: A valid JSON floating point number.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 4. Table of ColumnBasedTable Data Properties, Section IEEE 754 Exceptions

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ColumnsOfValues[].Floats[]|[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[0] [AbstractNumberArray.1.0.0](../abstract/AbstractNumberArray.1.0.0.md) anyOf[1]|enum string|optional|IEEE 754 Exceptions|An array of IEEE 754 floating point numbers, supporting also absent (nullable floating point numbers). Fragment Description: The placeholders for NaN, +Infinity and -Infinity since JSON does not support specific symbols for those.|<code>NaN&#124;+Infinity&#124;-Infinity</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NaN|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 5. Table of ColumnBasedTable Data Properties, Section Absent Float Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_ColumnsOfValues[]_|_[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[1] [AbstractStringArray.1.0.0](../abstract/AbstractStringArray.1.0.0.md)_|_object_|_optional_|_AbstractStringArray_|_A schema fragment for an array of nullable strings, i.e., elements of type null or a valid string._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ColumnsOfValues[].ValueType|[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[1] [AbstractStringArray.1.0.0](../abstract/AbstractStringArray.1.0.0.md)|enum string|required|Value Type|The type discriminator in the AbstractColumnValues structure.|<code>NullableStringArray</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NullableStringArray|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 6. Table of ColumnBasedTable Data Properties, Section String Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ColumnsOfValues[].Strings[]|[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[1] [AbstractStringArray.1.0.0](../abstract/AbstractStringArray.1.0.0.md) anyOf[0]|string|optional|String Value|An array of strings, supporting also absent values as null (nullable strings). Fragment Description: A valid string value.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 7. Table of ColumnBasedTable Data Properties, Section Absent String Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_ColumnsOfValues[]_|_[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[2] [AbstractBooleanArray.1.0.0](../abstract/AbstractBooleanArray.1.0.0.md)_|_object_|_optional_|_AbstractBooleanArray_|_A schema fragment for an array of nullable boolean (tri-state), i.e., elements of type null or a valid true or false._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ColumnsOfValues[].ValueType|[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[2] [AbstractBooleanArray.1.0.0](../abstract/AbstractBooleanArray.1.0.0.md)|enum string|required|Value Type|The type discriminator in the AbstractColumnValues structure.|<code>NullableBooleanArray</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NullableBooleanArray|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 8. Table of ColumnBasedTable Data Properties, Section Boolean Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ColumnsOfValues[].Booleans[]|[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[2] [AbstractBooleanArray.1.0.0](../abstract/AbstractBooleanArray.1.0.0.md) anyOf[0]|boolean|optional|Boolean Value|An array of boolean, supporting also absent values as null (nullable boolean). Fragment Description: A value boolean value, true or false.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 9. Table of ColumnBasedTable Data Properties, Section Absent Boolean Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|_ColumnsOfValues[]_|_[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[3] [AbstractIntegerArray.1.0.0](../abstract/AbstractIntegerArray.1.0.0.md)_|_object_|_optional_|_AbstractIntegerArray_|_A schema fragment for an array of nullable integers, i.e., elements of type null or a valid integer._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ColumnsOfValues[].ValueType|[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[3] [AbstractIntegerArray.1.0.0](../abstract/AbstractIntegerArray.1.0.0.md)|enum string|required|Value Type|The type discriminator in the AbstractColumnValues structure.|<code>NullableIntegerArray</code>|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|NullableIntegerArray|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 10. Table of ColumnBasedTable Data Properties, Section Integer Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ColumnsOfValues[].Integers[]|[AbstractColumnValues.1.0.0](../abstract/AbstractColumnValues.1.0.0.md) oneOf[3] [AbstractIntegerArray.1.0.0](../abstract/AbstractIntegerArray.1.0.0.md) anyOf[0]|integer|optional|Integer Value|An array of integers, supporting also absent values as null (nullable integers). Fragment Description: A valid integer number.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## 11. Table of ColumnBasedTable Data Properties, Section Absent Integer Value

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|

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
_**Copyright 2024, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._