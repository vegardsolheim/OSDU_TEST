<a name="TOC"></a>

[[_TOC_]]

# ChronoStratigraphy and Other Stratigraphies

The OSDU reference values re-publish the contents of
the [International Chronostratigraphic Chart](https://stratigraphy.org/timescale/) published by ICS
(International Commission on Stratigraphy) at [stratigraphy.org](https://stratigraphy.org).

As an example, we look at Moscovian in the chronostratigraphic chart in the context of the OSDU data model consisting
of:

* [`osdu:wks:reference-data--StratigraphicRoleType:1.0.0`](../../../E-R/reference-data/StratigraphicRoleType.1.0.0.md)
* [`osdu:wks:reference-data--StratigraphicColumnRankUnitType:1.0.0`](../../../E-R/reference-data/StratigraphicColumnRankUnitType.1.0.0.md)
* [`osdu:wks:reference-data--ChronoStratigraphy:1.0.0`](../../../E-R/reference-data/ChronoStratigraphy.1.0.0.md)

![ExampleSectionChronoStratigraphy.png](Illustrations/ExampleSectionChronoStratigraphy.png)

###### Moscovian

* The [record](records/Moscovian.json) is associated to the rank [`Chronostratigraphic.Stage`](records/C.4.Stage.json),
  which has Rank 4 (the rightmost column).
* The `id` contains the full, cumulative
  hierarchy `Phanerozoic.Paleozoic.Carboniferous.Pennsylvanian.MiddlePennsylvanian.Moscovian`.
* `ParentIDs` has one member, relating to MiddlePennsylvanian.

##### Middle Pennsylvanian

* The  [record](records/MiddlePennsylvanian.json) is associated to the
  rank [`Chronostratigraphic.Series`](records/C.3.Series.json), which has Rank 3.
* The `id` contains the full, cumulative
  hierarchy `Phanerozoic.Paleozoic.Carboniferous.Pennsylvanian.MiddlePennsylvanian`.
* `ParentIDs` has one member, relating to Pennsylvanian.

#### Pennsylvanian

* The [record](records/Pennsylvanian.json) is associated to the
  rank [`Chronostratigraphic.Series`](records/C.3.Series.json), which also has Rank 3. MiddlePennsylvanian is the child
  series or sub-series of Pennsylvanian, meaning that MiddlePennsylvanian and Pennsylvanian share the same column by
  Rank, but Pennsylvanian appears 'left of' MiddlePennsylvanian due to the parent-child relationship in a common rank.
* The `id` contains the full, cumulative hierarchy `Phanerozoic.Paleozoic.Carboniferous.Pennsylvanian`.
* `ParentIDs` has one member, relating to Carboniferous.

### Carboniferous

* The [record](records/Carboniferous.json) is associated to the
  rank [`Chronostratigraphic.System`](records/C.2.System.json), which has Rank 2.
* The `id` contains the full, cumulative hierarchy `Phanerozoic.Paleozoic.Carboniferous`.
* `ParentIDs` has one member, relating to Paleozoic.

## Paleozoic

* The [record](records/Paleozoic.json) is associated to the
  rank [`Chronostratigraphic.Erathem`](records/C.1.Erathem.json), which has Rank 1.
* The `id` contains the full, cumulative hierarchy `Phanerozoic.Paleozoic`.
* `ParentIDs` has one member, relating to Phanerozoic.

# Phanerozoic

* The [record](records/Phanerozoic.json) is associated to the
  rank [`Chronostratigraphic.Eonothem`](records/C.0.Eonothem.json), which has Rank 0.
* The `id` contains only the code `Phanerozoic`.
* `ParentIDs` is an empty array meaning the root level of the hierarchy is found.


