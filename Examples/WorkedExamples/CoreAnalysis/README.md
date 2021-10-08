[[_TOC_]]

# 2021-09-27
![E-R Status 2021-09-27](_Illustrations/e-r-2021-09-27.png)

* **master-data**
  * [master-data--Core](../../../E-R/master-data/Core.1.0.0.md)  updated, DepthShifts[] swapped for WellLog relationship
  * [master-data--RockSample](../../../E-R/master-data/RockSample.1.0.0.md)
  * [master-data--RockStorageFacility](../../../E-R/master-data/RockStorageFacility.1.0.0.md)
* **reference-data** (unchanged)
  * [reference-data--CoreType](../../../E-R/reference-data/CoreType.1.0.0.md)
  * [reference-data--CorePreservationType](../../../E-R/reference-data/CorePreservationType.1.0.0.md)
  * [reference-data--CoringFluidType](../../../E-R/reference-data/CoringFluidType.1.0.0.md)
  * [reference-data--RockSampleType](../../../E-R/reference-data/RockSampleType.1.0.0.md)

# 2021-10-07

![E-R Status 2021-10-07](_Illustrations/e-r-2021-10-07.png)

* **master-data**
  * [master-data--Core](../../../E-R/master-data/Core.1.0.0.md)  updated, DepthShifts[] swapped for WellLog relationship
  * [master-data--RockSample](../../../E-R/master-data/RockSample.1.0.0.md) unchanged
* **work-product-component**
  * [work-product-component--RockSampleAnalysis](../../../E-R/work-product-component/RockSampleAnalysis.1.0.0.md) new
  * [work-product-component--WellLog](../../../E-R/work-product-component/WellLog.1.1.0.md) referenced from Core and RockSampleAnalysis
* **reference-data**
  * [reference-data--PressureMeasurementType](../../../E-R/reference-data/PressureMeasurementType.1.0.0.md) new
  * [reference-data--RockSampleAnalysisFluidType](../../../E-R/reference-data/RockSampleAnalysisFluidType.1.0.0.md) new
  * [reference-data--RockSampleAnalysisMethodType](../../../E-R/reference-data/RockSampleAnalysisMethodType.1.0.0.md) new
  * [reference-data--RockSampleAnalysisType](../../../E-R/reference-data/RockSampleAnalysisType.1.0.0.md) new
  * [reference-data--CoreType](../../../E-R/reference-data/CoreType.1.0.0.md) unchanged
  * [reference-data--CorePreservationType](../../../E-R/reference-data/CorePreservationType.1.0.0.md) unchanged
  * [reference-data--CoringFluidType](../../../E-R/reference-data/CoringFluidType.1.0.0.md ) unchanged
  * [reference-data--RockSampleType](../../../E-R/reference-data/RockSampleType.1.0.0.md) unchanged

# Reference Value Overview
Below the names of the donated values per reference value type:

| RockSampleAnalysisType        | RockSampleAnalysisMethodType | RockSampleAnalysisFluidType | PressureMeasurementType |
|-------------------------------|------------------------------|-----------------------------|-------------------------|
| Cation Exchange Capacity      | Air                          | Air                         | Ambient                 |
| Cementation Exponent          | Amott                        | Brine                       | Overburden              |
| Compressibility               | Boyles Law                   | Gas                         |                         |
| Drainage Capillary Pressure   | Brine Saturation             | Helium                      |                         |
| Fluid Compatibility           | Buoyancy                     | Mercury                     |                         |
| Formation Resistivity Factor  | Centrifuge                   | Oil                         |                         |
| Grain Density                 | Continuous Injection         |                             |                         |
| Grain Size Analysis           | Dean Stark                   |                             |                         |
| Horizontal Permeability       | Helium Injection             |                             |                         |
| Imbibition Capillary Pressure | High-pressure                |                             |                         |
| Interfacial tension           | Hydrostatic                  |                             |                         |
| NMR                           | Klinkenberg                  |                             |                         |
| QV                            | LPSA                         |                             |                         |
| Resistivity Index             | Membrane Potential           |                             |                         |
| Saturation Exponent           | Multiple Salinity            |                             |                         |
| Total Porosity                | Pendant Drop                 |                             |                         |
| Vertical Permeability         | Porous Plate                 |                             |                         |
| Water Saturation              | Pressure equilibrium         |                             |                         |
| Wettability                   | Probe                        |                             |                         |
|                               | Relative - Steady state      |                             |                         |
|                               | Relative - Unsteady state    |                             |                         |
|                               | Retort                       |                             |                         |
|                               | Sieve Analysis               |                             |                         |
|                               | Titration                    |                             |                         |
|                               | Triaxial                     |                             |                         |
|                               | Uniaxial                     |                             |                         |
|                               | USBM                         |                             |                         |

# Depth Shift via WellLog
The situation is sketched below, a depth annotated picture by Chris Shield [Shell]. 
The original core sections 1-3 retrieved from the wellbore are shown on the left. 
For transport reasons the original sections are cut - and in this example we record the cut sections
in the `data.CoreSections[]` array of the `master-data--Core`.

Later analysis will depth match the cores by correlation of, e.g., a log GR and a core GR. 
Both will be represented as [`work-product-component--WellLog`](../../../E-R/work-product-component/WellLog.1.1.0.md). 

The results of the matching is recorded in another WellLog instance based on the correlations, see annotated depths on core GR and log GR.
The [example WellLog record is available here](./records/work-product-component/DepthMatchingWellLog.json). It would be referred to by `master-data--Core` in `data.PreferredDepthShifts`)
the actual log dataset - here for convenience presented as CSV - can be viewed [here](./records/data/CoreToLogDepth.csv).

![CoreSections.png](_Illustrations/CoreSections.png)

---
---
# Previous Proposals Core and Core Analysis (not updated)
This section contains worked examples for the Core Analysis model. 
The [presentation](_Illustrations/OSDU_Ingestion.pptx) sketches the ingestion 
and curation process.

## Current Workflow
![IngestionWorkflow.png](_Illustrations/IngestionWorkflow.png)

1. Raw Document Ingestion
1. Template Standardization
1. Curation (QA/QC)
1. Final creation of work+product-component records and content datasets

## Core Analysis Structure

![SimplifiedER.png](_Illustrations/SimplifiedER.png)


## Laser Particle Size Analysis (LPSA)
### Sample 1
   1. Step (1) ingests the original report/dataset (MS Excel document)  as 
      [`work-product-component--Document` record](datatypes/lpsa/records/LPSA.example-1.Original.WPC--Document.json). 
      This record refers to 
      1. [CoreSample](./datatypes/lpsa/records/LPSA.example-1.CoreSample.json) belonging to a
      1. [Core Interval](./datatypes/lpsa/records/LPSA.example-1.IsolatedInterval.1.0.0.json)   as `IsolatedInterval`
      1. the original [file](./datatypes/lpsa/LPSA%20Sample%20File%201.xls) via `data.Datasets[]` to a 
         [`dataset--File.XLSX` dataset](datatypes/lpsa/records/LPSA.example-1.Original.dataset--XLSX.json), and
      1. an artifact, easy to read [PDF dataset](./datatypes/lpsa/LPSA_Sample_File_1.summary.xls.pdf), via 
         [`data.Artefacts[]`to a PDF file dataset](datatypes/lpsa/records/LPSA.example-1.Original.dataset--PDF.Artefact.json).  
         
      Step (1) &rarr; [manifest](datatypes/lpsa/records/LPSA.example-1.Original.Manifest.json) (WPC only, assuming the master-data were already present)
   1. Step (2) standardizes and step (3) curates the [Curated standard CSV data content](./datatypes/lpsa/LPSA%20Sample%20File%201.csv).
   1. Step (4) creates/ingests the [LPSA `work-product-component--Core Analysis` record](datatypes/lpsa/records/LPSA.example-1.Curated.WPC-CoreAnalysis.json), which
      1. associates the [curated CSV dataset](datatypes/lpsa/records/LPSA.example-1.Curated.dataset--CSV.LPSA.CVX.json) via `data.Components[]`.
      1. The original documents are recorded via `data.LineageAssertions[]`.

      Step (4) &rarr; [manifest](datatypes/lpsa/records/LPSA.example-1.Curated.Manifest.json)

### Sample 2
   1. Step (1) ingests the original report/dataset (MS Excel document)  as 
      [`work-product-component--Document` record](datatypes/lpsa/records/LPSA.example-2.Original.WPC--Document.json.json). 
      This record refers to 
      1. the original [file](./datatypes/lpsa/LPSA%20Sample%20File%202.xls) via `data.Datasets[]` to a 
         [`dataset--File.XLSX` dataset](datatypes/lpsa/records/LPSA.example-2.Original.dataset--XLSX.json.json), and
      1. an artifact, easy to read [PDF dataset](./datatypes/lpsa/LPSA_Sample_File_2.summary.xls.pdf), via 
         [`data.Artefacts[]`to a PDF file dataset](datatypes/lpsa/records/LPSA.example-2.Original.dataset--PDF.Artefact.json.json).  

      Step (1) &rarr; [manifest](datatypes/lpsa/records/LPSA.example-2.Original.Manifest.json)       
   1. Step (2) standardizes and step (3) curates the [Curated standard CSV data content](./datatypes/lpsa/LPSA%20Sample%20File%202.csv).
   1. Step (4) creates/ingests the [LPSA `work-product-component--Core Analysis` record](datatypes/lpsa/records/LPSA.example-2.Curated.WPC-CoreAnalysis.json), which
      1. associates the [curated CSV dataset](datatypes/lpsa/records/LPSA.example-2.Curated.dataset--CSV.LPSA.CVX.json) via `data.Components[]`.
      1. The original documents are recorded via `data.LineageAssertions[]`.

      Step (4) &rarr; [manifest](datatypes/lpsa/records/LPSA.example-2.Curated.Manifest.json)


## Routine Core Analysis (RCA) - not completed
1. Sample 1
   1. [Sample Report 1](./datatypes/rca/RCA_Sample_File_1.xlsx.pdf)
   1. Curated, [standard CSV data](./datatypes/rca/RCA_Curated_Sample1_Output.csv)   
   1. [RCA CoreAnalysis record](./datatypes/rca/records/RCA-CoreAnalysis-1.json), for reference 
      the [R2-style manifest](./datatypes/rca/CoreAnalysisRCASample_1.json)
1. Sample 2
   1. Sample Report 2, [page 1](./datatypes/rca/RCA_Sample_File_2.1.xlsx.pdf) and 
      [page 2](./datatypes/rca/RCA_Sample_File_2.2.xlsx.pdf)
   1. Curated, [standard CSV data](./datatypes/rca/RCA_Curated_Sample2_Output.csv)  
   1. [Core Analysis example record](./datatypes/rca/CoreAnalysisRCASample_2.json)    
      (Note: This is using the wrong R2 style schema!)

# Appendix
## Additional Reference Data
1. Grain size unit 'phi' [manifest](./datatypes/lpsa/records/phi-UnitOfMeasure.json) for
   `reference-data--UnitOfMeasure`.
