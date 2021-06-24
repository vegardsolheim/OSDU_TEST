[[_TOC_]]

# Core and Core Analysis
This section contains worked examples for the Core Analysis model. 
The [presentation](_Illustrations/OSDU_Ingestion.pptx) sketches the ingestion 
and curation process.

## Current Workflow
![IngestionWorkflow.png](_Illustrations/IngestionWorkflow.png)

1. Raw Document Ingestion
1. Template Standardization
1. Curation (QA/QC)
1. Final creation of work+product-component records and content datasets

## Routine Core Analysis (RCA)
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


## Laser Particle Size Analysis (LPSA)
1. Sample 1
   1. [Sample Report (Summary)](./datatypes/lpsa/LPSA_Sample_File_1.summary.xls.pdf), and 
      [full xlsx workbook](./datatypes/lpsa/LPSA%20Sample%20File%201.xls)
   1. [Curated standard CSV data](./datatypes/lpsa/LPSA Sample File 1.csv)
   1. [LPSA Core Analysis record](./datatypes/lpsa/records/LPSA-CoreAnalysis-1.json), 
      for reference [R2-style manifest](./datatypes/lpsa/CoreAnalysisLPSASample.json)

1. Sample 2
   1. [Sample Report (Summary)](./datatypes/lpsa/LPSA_Sample_File_2.summary.xls.pdf), and 
      [full xlsx workbook](./datatypes/lpsa/LPSA%20Sample%20File%202.xls)
   1. [Curated standard CSV data](./datatypes/lpsa/LPSA Sample File 2.csv)
   1. [LPSA Core Analysis record](./datatypes/lpsa/records/LPSA-CoreAnalysis-2.json), 
      for reference [R2-style manifest](./datatypes/lpsa/CoreAnalysisLPSASample.json)


# Appendix
## Additional Reference Data
1. Grain size unit 'phi' [manifest](./datatypes/lpsa/records/phi-UnitOfMeasure.json) for
   `reference-data--UnitOfMeasure`.
