<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

Changes since: 2022-11-09

* [Detailed Change Log](ChangesAfter-2022-11-09.md) for reference values.

# Reference Value Changes

## ExternalReferenceValueMapping:1.0.0 (New)

This reference value list only contains examples - not to be taken seriously even as a starting point. The example
records only explain three ways of usage.

* The examples use the `ExternalCatalogNamespace:EDS`. For completeness, EDS has been added to the
  ExternalCatalogNamespace list (LOCAL governance).
* The data.Description explains the class/purpose of the example:

| `id`                                                                                          | Name                               | Description                                                                                                   |
|-----------------------------------------------------------------------------------------------|------------------------------------|---------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.Added                   | EDS.Global.Added                   | Example of multiple ResourceCurationStatus mapping records without NameAlias (many records, simpler look-up). |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.Created                 | EDS.Global.Created                 | Example of multiple ResourceCurationStatus mapping records without NameAlias (many records, simpler look-up). |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.OFFSHORE                | EDS.Global.OFFSHORE                | Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).   |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.Offshore                | EDS.Global.Offshore                | Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).   |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.Off                     | EDS.Global.Off                     | Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).   |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.OFF                     | EDS.Global.OFF                     | Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).   |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.ONSHORE                 | EDS.Global.ONSHORE                 | Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).   |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.onshore                 | EDS.Global.onshore                 | Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).   |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.ON                      | EDS.Global.ON                      | Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).   |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.on                      | EDS.Global.on                      | Example of multiple OperatingEnvironment mapping records without NameAlias (many records, simpler look-up).   |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.OpsEnvironment.Offshore | EDS.Global.OpsEnvironment.Offshore | Example of a single OperatingEnvironment mapping record with NameAlias (less records, more complex query).    |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.OpsEnvironment.Onshore  | EDS.Global.OpsEnvironment.Onshore  | Example of a single OperatingEnvironment mapping record with NameAlias (less records, more complex query).    |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.SpudDate                | EDS.Global.SpudDate                | Example of multiple FacilityEventType mapping records without NameAlias (many records, simpler look-up).      |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.Spuddet                 | EDS.Global.Spuddet                 | Example of multiple FacilityEventType mapping records without NameAlias (many records, simpler look-up).      |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.TDR                     | EDS.Global.TDR                     | Example of multiple FacilityEventType mapping records without NameAlias (many records, simpler look-up).      |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Global.Well                    | EDS.Global.Well                    | Mapping example for an entity type to FacilityType.                                                           |-|
| partition-id:reference-data--ExternalReferenceValueMapping:EDS.Wellbore.Status.GAS-IDLE       | EDS.Wellbore.Status.GAS-IDLE       | Example for a complex mapping record from one source value to multiple property/value pairs.                  |-|


[Back to TOC](#TOC)

---

## MarkerType:1.0.1

MarkerType is now under PPDM governance (OPEN OSDU governance mode). The schema is patched to carry PPDM's description text. 

### Recommended MarkerType Values 

| `id`                                                         | Name                  | Description                                                                                                                                                                                                 |  
|--------------------------------------------------------------|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--MarkerType:Biostratigraphy      | Biostratigraphy       | A marker associated with a bio stratigraphic horizon. Biostratigraphy assigns relative ages of rock strata by using the fossil assemblages contained within them.                                           | 
| partition-id:reference-data--MarkerType:Chronostratigraphy   | Chronostratigraphy    | A marker associated with a chronostratigraphic horizon. Chronostratigraphic studies the ages of rock strata in relation to time.                                                                            | 
| partition-id:reference-data--MarkerType:FluidStratigraphy    | Fluid Stratigraphy    | A marker associated with seismic reflection related to a uniform fluid interface (e.g. oil-water contact).                                                                                                  | 
| partition-id:reference-data--MarkerType:Lithostratigraphy    | Lithostratigraphy     | A marker associated with a lithostratigraphic horizon. Lithostratigraphy studies rock layers on the basis of their physical composition and structure.                                                      | 
| partition-id:reference-data--MarkerType:Magnetostratigraphy  | Magnetostratigraphy   | A magneto stratigraphic marker. Magneto-stratigraphy is a geophysical correlation technique used to date sedimentary and volcanic sequences.                                                                | 
| partition-id:reference-data--MarkerType:SequenceStratigraphy | Sequence Stratigraphy | A marker in a sequence stratigraphy interpretation. Sequence stratigraphy divides sedimentary deposits into units separated by unconformity surfaces as a way to model the depositional history of a basin. | 
| partition-id:reference-data--MarkerType:Unspecified          | Unspecified           | A general kind of seismic marker having no stratigraphic interpretation.                                                                                                                                    | 

### Deprecated MarkerType Values 

| Deprecated `id`                                             | Superseded by ìd`                                            | Superseded Name      | Description                                                                                                                                                                                                                                                                                  |
|-------------------------------------------------------------|--------------------------------------------------------------|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--MarkerType:BioStratigraphy     | partition-id:reference-data--MarkerType:Biostratigraphy      | Biostratigraphy      | DEPRECATED: Please use Code="Biostratigraphy" with Name="Biostratigraphy" instead. A bio-stratigraphic marker. Bio-stratigraphy is the branch of stratigraphy which focuses on correlating and assigning relative ages of rock strata by using the fossil assemblages contained within them. |
| partition-id:reference-data--MarkerType:ChronoStratigraphy  | partition-id:reference-data--MarkerType:Chronostratigraphy   | Chronostratigraphy   | DEPRECATED: Please use Code="Chronostratigraphy" with Name="Chronostratigraphy" instead. A chrono-stratigraphic marker. Chrono-stratigraphy is the branch of stratigraphy that studies the ages of rock strata in relation to time.                                                          |
| partition-id:reference-data--MarkerType:LithoStratigraphy   | partition-id:reference-data--MarkerType:Lithostratigraphy    | Lithostratigraphy    | DEPRECATED: Please use Code="Lithostratigraphy" with Name="Lithostratigraphy" instead. A litho-stratigraphic marker. Litho-stratigraphy is a sub-discipline of stratigraphy, the geological science associated with the study of strata or rock layers.                                      |
| partition-id:reference-data--MarkerType:MagnetoStratigraphy | partition-id:reference-data--MarkerType:Magnetostratigraphy  | Magnetostratigraphy  | DEPRECATED: Please use Code="Magnetostratigraphy" with Name="Magnetostratigraphy" instead. A magneto stratigraphic marker. Magneto-stratigraphy is a geophysical correlation technique used to date sedimentary and volcanic sequences.                                                      |
| partition-id:reference-data--MarkerType:Seismic             | partition-id:reference-data--MarkerType:SequenceStratigraphy | SequenceStratigraphy | DEPRECATED: Please use Code="SequenceStratigraphy" with Name="SequenceStratigraphy" instead. A seismic marker, typically based on an interpretation of seismic reflection data at a depth for well log correlation.                                                                          |

[Back to TOC](#TOC)

---

## RepresentationType:1.0.0

The description for code Regular2DGrid is corrected:

| `id`                                                          | Name            | Description                                                                                                                                                                                                                                 |
|---------------------------------------------------------------|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| partition-id:reference-data--RepresentationType:Regular2DGrid | Regular 2D Grid | A 2D representation based on a regular lattice defined in the (typically projected) coordinate reference system associated to the entity. The lattice may be matching a SeismicBinGrid when used in the context of seismic interpretations. |

[Back to TOC](#TOC)

---

