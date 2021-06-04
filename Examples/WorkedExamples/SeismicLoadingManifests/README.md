[[_TOC_]]

# Seismic Manifest Loading

## Ingestion Use Case
The use case is the following:
1. A SEG-Y revision 0 bulk file is uploaded to the cloud. 
1. A [manifest](Examples/Manifests/seismic-manifest.json) is prepared. This manifest conforms to the
   manifest schema as define in 
   [this DD schema repo branch](../../../Generated/manifest/Manifest.1.0.0.json)
   .
1. The manifest is passed as payload to the ingestion service (API to be defined), 
   the body of the POST message is likely to refer to the manifest schema, which is 
   flexible enough to carry any type of metadata record bound for ingestion
1. The ingestion service receives the request, including 
   [manifest](Examples/Manifests/seismic-manifest.json) payload. 
   1. Validate the payload contents, 
      1. Validate the manifest against the 
         [manifest schema](../../../Generated/manifest/Manifest.1.0.0.json).
      1. Iterate over the items in the manifest, for each item
         1. Resolve the item `kind` with the Schema Service to obtain the item schema.
         1. Validate the item against the item resolved schema.
   1. Iterate over the items in the manifest, for each item
      1. Determine whether a specific workflow has been registered with
         the `kind`.
         * if yes, invoke the workflow with the item in context
         * else, invoke a default workflow, which simply sends the item to the Storage Service.  
1. Assume there is a workflow registered for the combination `osdu:wks:work-product-component.SeismicTraceData:1.0.0` 
   and `osdu:wks:dataset--.FileCollection.SEGY:1.0.0`. Then this workflow
   1. Creates the `FileCollection.SEGY` dataset metadata records in Storage.
   1. Augments the `SeismicTraceData` work-product-component and replaces `
      surrogate-key:file-1` with the `id`
      received from the dataset metadata creation in i).
   1. Creates the `SeismicTraceData` work-product-component metadata in Storage.
   1. Augments the `WorkProduct` and replaces `surrogate-key:wpc-1` with the `id` received
      from Storage during the `SeismicTraceData` metadata creation in iii.
   1. Creates the `WorkProduct` metadata in storage.
   1. Invokes sub-workflow to create the OVDS dataset (Artefact creation).
   1. The artefact is registered as `FileCollection.Bluware.OVDS` dataset with the Storage service.
   1. Augments the `SeismicTraceData` work-product-component and adds the artefact 
      dataset id to the Artefacts array received from the previous workflow in vii.
   1. Invokes enrichment to compute live-trace outline, statistics, header extraction, etc.
   1. Augments the `SeismicTraceData` work-product-component with the results from the 
      enrichment in ix.
      
## Outcome
Outcome (WorkProduct instance is omitted):
1. SeismicTraceData wpc [record, enriched](Examples/Records/seismic/seismic-wpc.json)
1. Original SEG-Y file [record](Examples/Records/seismic/seismic-segy-file.json)
1. Artefact OVDS dataset [record](Examples/Records/seismic/seismic-ovds-file.json)
       
## Schemas
Here the schemas involved in this exercise:
1. [Manifest](../../../Generated/manifest/Manifest.1.0.0.json)
1. [SeismicTraceData](../../../Generated/work-product-component/SeismicTraceData.1.0.0.json)
1. [FileCollection.SEGY](../../../Generated/dataset/FileCollection.SEGY.1.0.0.json)
1. [FileCollection.Bluware.OVDS](../../../Generated/dataset/FileCollection.Bluware.OpenVDS.1.0.0.json)
