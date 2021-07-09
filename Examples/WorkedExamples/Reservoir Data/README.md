[[_TOC_]]

# Reservoir data workflow ingestion

## Ingestion use case

The use case is the following: after creating a structural model, structural model inputs (horizon data points, fault sticks) and outputs (set of triangulated surfaces for fault network and horizon sets) are exported into a RESQMLTM file (FirstStructuralModel.epc and FirstStructuralModel.hdf5).


The file will be uploaded and OSDU ingestion will be started (and data will be registered in Reservoir DDMS)

## Ingestion steps

1.	A RESQMLTM 2.0.1 file is uploaded to the cloud (FirstStructuralModel.epc and FirstStructuralModel.hdf5)
2.	RESQML Workflow ingestion is launched through AirFlow DAG, generating a Manifest. The Manifest contains different part:
•	Datasets to represent .hdf5 + .epc
•	MasterData for high-level reservoir description
•	WP: one work product 
•	WPCs: one work product component per .xml file in the .epc file (might be up to 100 based on the number of faults and horizons in the model)
   
![image.png](./ManifestParts.png)


3.	The manifest is validated and sent to DocumentDB. The ingestion service receives the request, including manifest payload. 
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

4.	In parallel of RESQML workflow ingestion, data (.hdf5 + .epc) is sent to ReservoirDDMS
a.	ETP API is used for communication to the Reservoir DDMS 
b.	.xml documents (zippes in .epc file) and binary data arrays are sent and stored to ReservoirDDMS tables
