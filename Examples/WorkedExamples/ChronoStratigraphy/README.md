<a name="TOC"></a>

[[_TOC_]]

# ChronoStratigraphy

The OSDU reference values re-publish the contents of
the [International Chronostratigraphic Chart](https://stratigraphy.org/timescale/) published by ICS
(International Commission on Stratigraphy) at [stratigraphy.org](https://stratigraphy.org).

As an example, we look at Moscovian in the chronostratigraphic chart in the context of the OSDU data model consisting
of:

* [`osdu:wks:reference-data--StratigraphicRoleType:1.0.0`](../../../E-R/reference-data/StratigraphicRoleType.1.0.0.md)
* [`osdu:wks:reference-data--StratigraphicColumnRankUnitType:1.0.0`](../../../E-R/reference-data/StratigraphicColumnRankUnitType.1.0.0.md)
* [`osdu:wks:reference-data--ChronoStratigraphy:1.0.0`](../../../E-R/reference-data/ChronoStratigraphy.1.0.0.md)

For ChronoStratigraphy all records are in the context
of [`StratigraphicRoleType`](../../../E-R/reference-data/StratigraphicRoleType.1.0.0.md)
== [`ChronoStratigraphic`](records/Chronostratigraphic.json)
.

![ExampleSectionChronoStratigraphy.png](Illustrations/ExampleSectionChronoStratigraphy.png)

The above figure shows the ChronoStratigraphy-relevant types and their relations. The example Muscovian is shown in
context of the chart. The column rank is given via the `StratigraphicColumnRankUnitType` `data.Rank`.

[Back to TOC](#TOC)

###### Moscovian

* The [record](records/Moscovian.json) is associated to the rank [`Chronostratigraphic.Stage`](records/C.4.Stage.json),
  which has Rank 4 (the rightmost column).
* The `id` contains the full, cumulative
  hierarchy `Phanerozoic.Paleozoic.Carboniferous.Pennsylvanian.MiddlePennsylvanian.Moscovian`.
* `ParentIDs` has one member, relating to MiddlePennsylvanian.
* `ChildCodes` is empty since this is a leaf in the tree. Note that this property is not defined as relationship - to
  avoid cyclic dependencies in the relationships.

<details>

<summary markdown="span">Moscovian Record</summary>

<OsduImportSchemaFragment>[Moscovian Record](./records/Moscovian.json)</OsduImportSchemaFragment>

</details>


##### Middle Pennsylvanian

* The  [record](records/MiddlePennsylvanian.json) is associated to the
  rank [`Chronostratigraphic.Series`](records/C.3.Series.json), which has Rank 3.
* The `id` contains the full, cumulative
  hierarchy `Phanerozoic.Paleozoic.Carboniferous.Pennsylvanian.MiddlePennsylvanian`.
* `ParentIDs` has one member, relating to Pennsylvanian.
* `ChildCodes` has one member, the full cumulative code for Moscovian. Note that this property is not defined as
  relationship - to avoid cyclic dependencies in the relationships.

<details>

<summary markdown="span">Middle Pennsylvanian Record</summary>

<OsduImportSchemaFragment>[Middle Pennsylvanian Record](./records/MiddlePennsylvanian.json)</OsduImportSchemaFragment>

</details>

#### Pennsylvanian

* The [record](records/Pennsylvanian.json) is associated to the
  rank [`Chronostratigraphic.Series`](records/C.3.Series.json), which also has Rank 3. MiddlePennsylvanian is the child
  series or sub-series of Pennsylvanian, meaning that MiddlePennsylvanian and Pennsylvanian share the same column by
  Rank, but Pennsylvanian appears 'left of' MiddlePennsylvanian due to the parent-child relationship in a common rank.
* The `id` contains the full, cumulative hierarchy `Phanerozoic.Paleozoic.Carboniferous.Pennsylvanian`.
* `ParentIDs` has one member, relating to Carboniferous.
* `ChildCodes` has four members, all a full cumulative codes for the siblings of MiddlePennsylvanian. Note that this
  property is not defined as relationship - to avoid cyclic dependencies in the relationships.

<details>

<summary markdown="span">Pennsylvanian Record</summary>

<OsduImportSchemaFragment>[Pennsylvanian Record](./records/C.3.Series.json)</OsduImportSchemaFragment>

</details>

### Carboniferous

* The [record](records/Carboniferous.json) is associated to the
  rank [`Chronostratigraphic.System`](records/C.2.System.json), which has Rank 2.
* The `id` contains the full, cumulative hierarchy `Phanerozoic.Paleozoic.Carboniferous`.
* `ParentIDs` has one member, relating to Paleozoic.
* `ChildCodes` has two members, full cumulative codes for Mississippian and Pennsylvanian. Note that this
  property is not defined as relationship - to avoid cyclic dependencies in the relationships.

<details>

<summary markdown="span">Carboniferous Record</summary>

<OsduImportSchemaFragment>[Carboniferous Record](./records/C.2.System.json)</OsduImportSchemaFragment>

</details>

## Paleozoic

* The [record](records/Paleozoic.json) is associated to the
  rank [`Chronostratigraphic.Erathem`](records/C.1.Erathem.json), which has Rank 1.
* The `id` contains the full, cumulative hierarchy `Phanerozoic.Paleozoic`.
* `ParentIDs` has one member, relating to Phanerozoic.
* `ChildCodes` has six members, full cumulative codes from Permian to Cambrian. Note that this
  property is not defined as relationship - to avoid cyclic dependencies in the relationships.

<details>

<summary markdown="span">Paleozoic Record</summary>

<OsduImportSchemaFragment>[Paleozoic Record](./records/C.1.Erathem.json)</OsduImportSchemaFragment>

</details>

# Phanerozoic

* The [record](records/Phanerozoic.json) is associated to the
  rank [`Chronostratigraphic.Eonothem`](records/C.0.Eonothem.json), which has Rank 0.
* The `id` contains only the code `Phanerozoic`.
* `ParentIDs` is an empty array meaning the root level of the hierarchy is found.
* `ChildCodes` has three members, full cumulative codes from Cenozoic to Paleozoic. Note that this
  property is not defined as relationship - to avoid cyclic dependencies in the relationships.

<details>

<summary markdown="span">Phanerozoic Record</summary>

<OsduImportSchemaFragment>[Phanerozoic Record](./records/C.0.Eonothem.json)</OsduImportSchemaFragment>

</details>

[Back to TOC](#TOC)

