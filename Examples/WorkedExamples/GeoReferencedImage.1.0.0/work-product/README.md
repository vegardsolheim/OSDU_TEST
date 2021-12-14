# WorkProduct versus ActivityTemplate/Activity

The examples below describe the same 'transaction', 
* one [SeismicTraceData record](../../SeismicLoadingManifests/Examples/Records/seismic/seismic-wpc.json) as input to an image extraction, and
* one [GeoReferencedImage output record](../work-product-component/SeismicImage-Example-embeddedSRD.json).
* the records are referenced by either 
  * a `work-product--SeismicGeoRefImageWorkProduct`, or
  * a (not required, but helpful for organization) `master-data--ActivityTemplate`, (which corresponds to the 'schema' of the `SeismicGeoRefImageWorkProduct`),  and 
    a `work-product-component--Activity` record.

![Comparison-WP-Activity.png](Comparison-WP-Activity.png)

## WorkProduct
* Example record for WorkProduct [SeismicGeoRefImageWorkProduct-Example.json](SeismicGeoRefImageWorkProduct-Example.json)


## ActivityTemplate/Activity
* Example record for [ActivityTemplate](ActivityTemplate_SeismicGeoRefImage.json)  (which corresponds to the 'schema' of the `SeismicGeoRefImageWorkProduct`)
* Example record for the [Activity instance](Activity_SeismicGeoRefImage.json).