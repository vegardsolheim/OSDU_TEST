# DDMS Footprint Repository

The URLs to the DDMS footprint resources are located in [DdmsFootprintInventory.json](DdmsFootprintInventory.json),
which is a simple JSON file with an array of string resources.

Currently, two DDMSs are covered, RAFS officially and Reservoir with a temporary link to Data Definition's community
repository (the resource with the correct schema is not yet published on the Reservoir DDMS site).

The resources are downloaded and cached in the `_doc/_DDMS/Cache` folder, when running
the [OsduSchemaComposer Function](../OsduSchemaComposer.md#functions), functions "_Domain Update: augment Entity -
Domain Association CSV and update Domain pages_" and/or "_Update PreferredSchemaVersions.1 with defaults_".

Re refresh of the schema documentation is indicated if content in the [E-R/_SubDomains folders](../../E-R/_SubDomains) changed.