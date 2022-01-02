<a name="TOC">Table of Contents</a>

[[_TOC_]]

# Geomatics OSDU 

The [two Use Cases](./_documents/GeomaticsUseCase.pdf)
(originally posted on Slack) are the foundation for this solution analysis. 
The proposal tries to sketch a short-term feasible implementation, which allows
an iterative development towards a more ideal implementation addressing the desires of 
the geomatics community.

# Use Case 1 - Global Map Visibility
#### Reference Diagram Use Case 1 
![GeomaticsUseCase1](_diagrams/GeomaticsUseCase1.png)
## (UC1-2,3) Interactions with Geodetic Definitions Catalog API
After the initial ingestion (1), data have to be associated to a CRS reference
so that the persisted, original coordinates are well-defined and ready for coordinate 
operations should they be required.

There is an enormous bandwidth of precision in the incoming data CRS definitions
reaching from just CRS names, EPSG numbers to exact definitions in modern exchange formats
(e.g. Energistics MLs, IOGP Pn/11).

The _Geodetic Definitions Catalog API_ can play a role in (2), (3) by supporting queries 
by name, EPSG codes and area of use. The standard contents is provided by IOGP's 
[EPSG GeoRepository API](https://apps.epsg.org/api/swagger/ui/index). Custom contents
is added by OSDU customers.

### Initial CRS Catalog schema
The initial minimal catalog structure is proposed in the 
[CoordinateReferenceSystem](../../E-R/reference-data/CoordinateReferenceSystem.1.0.0.md).

#### Class Diagram
![Class Diagram CRS](_diagrams/CoordinateReferenceSystem.png)

[&rarr; Back to Table of Contents](#TOC)

The schema is inspired by the 
[projjson model](https://github.com/OSGeo/PROJ/blob/b16b966b7484efd74a7364bd455ed3015d1009d6/data/projjson.schema.json#L222) and the 
EPSG GeoRepository generic [CoordRefSystem](https://apps.epsg.org/api/swagger/ui/index#!/CoordRefSystem/CoordRefSystem_Export)
which supports any specialization of a CoordinateReferenceSystem. The naming 
is mostly taken from the GeoRepository API. The schema
includes all properties of the specializations but individual records will 
only hold the relevant values.

#### Some deviations and Justifications
* `BoundCRS.BaseCRS` &rarr; `BoundCRS.SourceCRS` <br/>using 
  ISO/projjson naming and leaving BaseCRS free for the 
  geographic/geodetic CRS for projected CRSs
* Added `BoundCRS.TargetCRS` - which is the target GeodeticCRS
  declared in the `BoundCrs.Transformation`
* `AuthorityCode` is used throughout following ISO19111 ID. This is done to be able 
  to use the authority as a namespace separation for customizations.
* `CoordinateReferenceSystemType` as a discriminator for the specific schema 
  portions when specializations like in the
  [projjson model](https://github.com/OSGeo/PROJ/blob/b16b966b7484efd74a7364bd455ed3015d1009d6/data/projjson.schema.json#L222) and the 
  are introduced (this will __not__ be a breaking change).

Two example CRS catalog records are presented 
* [a projected CRS, EPSG:23031](./CRS_23031_example.json)
* [a bound CRS, EPSG:23031 bound to EPSG:1613](./CRS_23031024_example.json) 

[&rarr; Back to Table of Contents](#TOC)

###  Roadmap CRS Catalog
1. Add cartographic transformations (CT) as separate reference catalog type. This
   will enable CT selection support and CT customization. The approach can be as 
   superficial as in the `CoordinateReferenceSystem`reference type, i.e.
   linking an internal reference ID to an actionable transformation definition
   (`PersistableReference`).
   * Done: [CoordinateTransformation](../../E-R/reference-data/CoordinateTransformation.1.0.0.md)
1. Add the rest of the EPSG/ISO data model for spatial references to the 
   `reference-data` definitions.
1. Provide synchronization from the EPSG GeoRepository to the OSDU reference 
   data.

## (UC1-4) Tag Data with Spatial Context
Raw data schemas, which do not use OSDU primitive 
[`AbstractSpatialLocation`](../../E-R/abstract/AbstractSpatialLocation.1.0.0.md)
must be tagged with a 
[`AbstractMetaItem`](../../E-R/abstract/AbstractMetaItem.1.0.0.md) with 
`"Kind": "CRS"` and backward references to the coordinate properties in 
the `PropertyNames` array. Details are described in 
[FrameOfReference](./FrameOfReference.md). 

__Note that this is still a proposal, 
which needs to be ratified with the Data Definition Core Concepts work stream.__

## (UC1-6) Coordinate Operations Support
OSDU R3 needs to be able to produce a CRS definition, which is complete enough
to feed the _Geodesy API_ and the underlying geodesy engine implementation.

We accept the constraint to be backwards compatible with Esri systems and recognize 
that a safe translation ISO WKT  &rarr; Esri WKT and Esri WKT  &rarr;  ISO WKT is 
not available.

### Non-ISO Additions
The initial incarnation of the catalog will be incomplete compared to the
full EPSG registry. Over time this can be resolved by adding the EPSG data 
model to the OSDU schema. The ISO detail the EPSG GeoRepository delivers is
not immediately consumable by Esri compliant engines and data sources and 
sinks.

Therefore an Esri legacy compatible self-contained representation is added
(`PersistableReference`), see 
[PersistableReference in line 528](../../Authoring/reference-data/CoordinateReferenceSystem.1.0.0.json). 

#### (UC1-6, UC2-3,4) Consumed by Geodesy API
This is a stringified JSON structure containing Esri WKT (aka WKT1). This
self-contained structure is accepted by the R3 open source geodetic engine
implementation by INT using Apache SIS. The same self-contained structure 
is also accepted by the proprietary Esri implementation (deployed by 
Schlumberger).

#### Operation Pipeline

The `fromCRS` and `toCRS` self-contained `PersistableReference` strings enable
the engine to perform the coordinate operation pipeline as described in UC2-3.2.c:
1. De-projection from native CRS to native base geographic CRS (only if projected CRS)
1. Transformation from native base geodetic CRS to canvas base geodetic CRS if the 
   differ.
   1. Either via bound-CRS transformations or
   1. Via transformation identified by UC2-2.
1. Projection to canvas CRS (only if projected CRS).
1. Audit/Logging <br/>
   The Geodesy API produces an audit log. Example for the an operation between
   `PSAD56 * DMA-Ven [4248,1209]`  and boundCRS 
   `Trinidad 1903 * EOG-Tto Trin / Trinidad Grid [30200,10085]`:

```json
{
  "operationsApplied": [
    "transformation GCS_Provisional_S_American_1956 to GCS_WGS_1984 using PSAD_1956_To_WGS_1984_9; 19 points successfully transformed",
    "transformation GCS_WGS_1984 to GCS_Trinidad_1903 using Trinidad_1903_To_WGS_1984_2; 19 points successfully transformed",
    "conversion from GCS_Trinidad_1903 to Trinidad_1903_Trinidad_Grid; 19 points converted"
  ]
}
```

#### (UC1-6, UC2-3,4) Roadmap Geodesy API
1. Add a `convertPoint`/`convertGeoJson` to the Geodesy API signature that accepts
   1. `fromCRS` the input CRS, now also unbound;
   1. `toCRS` the target CRS, now also unbound;
   1. `transformation`, the CT, which connects the `GeodeticCoordSystem` 
       in `fromCRS` and `toCRS`.
   1. the array of points or GeoJSON.
1. Eventually this representation can be replaced by 
   * `projjson` or ISO19111 WKT
   * or a direct connection to the catalog. <br/>
     Both depend on the capability of 
     safe translations between ISO WKT &rarr; Esri WKT and Esri WKT  &rarr; 
     ISO WKT.

[&rarr; Back to Table of Contents](#TOC)

# Use Case 2 - Local Map Generation
#### Reference Diagram Use Case 2 
![GeomaticsUseCase2](_diagrams/GeomaticsUseCase2.png)

This use case relies on the already covered 
1. Data tagging (UC2-1) to recover the native spatial reference of the data, 
   [see (UC1-4) Tag Data with Spatial Context](GeomaticsOSDU.md#uc1-4-tag-data-with-spatial-context);
1. Geodesy API usage/consumption, 
   [see (UC1-6) Coordinate Operations Support](GeomaticsOSDU.md#uc1-6-coordinate-operations-support).
   
## (UC2-2) CT Selection
This use case demands a new capability to select a direct transformation between
two geodetic CRSs. It implies the existence of a reference data catalog for 
cartographic transformations (this does not exist yet).

#### Roadmap
1. Add reference-data/CoordinateTransformation, which corresponds to the EPSG
   GeoRepository access to 
   * single transformations
     [Transformation Get](https://apps.epsg.org/api/swagger/ui/index#!/Transformation/Transformation_Get).
   * concatenated transformations 
     [ConcatenatedOperation Get](https://apps.epsg.org/api/swagger/ui/index#!/ConcatenatedOperation/ConcatenatedOperation_Get)
   <br/>This catalog of `CoordinateTransformation` must carry enough context to support the guided selection
   required in (UC2-2) 
1. A method must be developed to select a CT deterministically, given the 
   source and target `GeodeticCRS`.
   * Derived from Usage? There are know cases where this fails.
   * Fall-back to a prioritized list (governed by geomatics)? This implies 
     another reference-data catalog.

[&rarr; Back to Table of Contents](#TOC)

# Summary R3 Changes
The summary of proposed changes in R3 is compiled separately in 
[Summary of Geomatics relevant Changes in R3](./GeomaticsR3.md).

****************************************
[&rarr; Back to Table of Contents](#TOC)

# Review

## Jin Zhu [Chevron]
   1. In [case 1](#use-case-1-global-map-visibility), if the
      good raw data already carries CRS context (if is early bound, it should also have 
      transformation for local datum and WGS84), that should be enough for normalization. 
      So why still need step 2&3 in here? then why a CRS catalog still needed? 
      Of course, a geodetic engine will be  still needed in here to run transformation.
      * **&rarr; Thomas Gehrmann:**  The use case is deliberately open to both preferences. I agree with 
        Jin that UC1 2/3 can be skipped **_if_** the incoming CRS is complete enough - 
        yet Steinar prefers to have the corporate catalog consulted. UC2 2 is also 
        not required if you are happy with the CT from the bound CRS. In case you 
        are not, there is UC2 2. I would argue we have the options covered. 
   2. In [case 2](#use-case-2-local-map-generation), for your question that if human 
      intervention is needed for transformation 
      selection, yes, I'd think so unless you have an early bound CRS. When ArcGIS pro 
      first came out few years ago, it tries to pick up a transformation for users and 
      it didn't go well. There are circumstance that user wants to decide the 
      transformation selection.

[&rarr; Back to Table of Contents](#TOC)

## Bert Kampes [Shell]:
Thank you Jin Zhu for thinking through it already.  I do still need to read 
   through the use cases better, and the steps/actions, but I agree we have 
   momentum here to get through it now and we can work it concretely with these 
   example data flows (still in smaller work group in Skype meetings I'd say).  
   * RE 1, I'd argue that late binding works for us and automatic CT selection based 
     on subsetting the CTs available in combination with the polygons, project 
     configuration settings or topozones, particularly for creating things to 
     click on or select in earthview to be delivered based on the original 
     coordinates.  But it won't work with 100 possible transformations from 
     A to B or not using polygon areas. 
     <br/><br/>
     From the description I gather it is seismic trace data (work product 
     component) with a p6/11 file, and that is a late binding definition with 
     IOGP common header, that I believe requires an implicit name and code 
     (if EPSG) and explicit full definition. 
     <br/>
     **&rarr; Thomas Gehrmann [SLB]:** _P6/11 allows for the definition of a 
     transformation. However, I would assume that this is rarely populated
     and therefore of limited practical use. The definition is done using 
     the `[HC,1,7,0]`  and `[HC,1,8,n]` records._
     <br/><br/>
     The aim is standards and automatic ingest.  Your OSDU instance will 
     contain reference data, say "CRS objects".  For example maybe OSDU is 
     configured with all EPSG CRSs and CTs that were in the EPSG Dataset v10 
     on 2020-07-09.  Then an admin marked a number of those as not applicable 
     (not to be used, effectively hidden from view), and perhaps adds a few 
     custom CRSs and CTs. <br/>**&rarr; Thomas Gehrmann [SLB]:** _This is an 
     important statement because this complicates the synchronization with the 
     EPSG registry contents. It means the universe must add this flag to the 
     transformation (and CRS) catalogs 'this item is approved for OSDU use'. 
     The EPSG deprecation mechanism cannot be used._  
     On ingest you have to tag the incoming data in the 
     OSDU database with the CRS "common key" (SRN) (and other information that 
     is like "master data" or say "header data", context to the actual seismic 
     data). Say the file you get does not have an EPSG code, or the parameters 
     it quotes cannot be directly matched to any CRS in OSDU already 
     (i.e., it is not exact or significantly deviates from the entries in 
     OSDU reference data per some ruleset).  Then what do you do?  
     <br/><br/> 
     Let's go for the positive first, say you find a good enough match.  
     Then you are done so far, you can create the SpatialLocation for the 
     seismic trace data.   So it is not successful.  To me that is full stop; 
     ask a geodesist to define the entity in the OSDU reference data using 
     the admin tool (though I think another company may allow under 
     geodetic integrity rules the entity to be automatically created 
     from a complete p6 header and move on as now the data is referenced and 
     has a trail; I would not as I like to control this tighter).
   * For 2, I'd argue early bound to WGS 84 is exactly the problem here.  
     You bind GDA94 data with a null transform to WGS 84, and you bind GDA2020 
     data/project to WGS 84 with a `null`
     transform; but you know you need to shift it by 2m from GDA94 to GDA2020.  
     By CT selection algorithm that prefers a direct CT valid in the area in 
     which the data is you solve it automatically here, and in general. 
     I can see a case with overlapping CT AoUs that are tricky (i.e., a 
     dataset falls in 2 CTs) and the algorithm could prefer the smallest 
     AoU that encompasses the data; but rather either kick it out then, or 
     handle it in the request when the application asks for the data.  
     (and expose what was done, with audit trail, and then it can be 
     undone; automatic selection does not mean no control);  PROJ7 
     documentation has a decision tree documented I saw a couple weeks 
     ago (somewhere in hundreds of pages pdf); and I could sketch how we 
     do it; but more or less it would be to first go from original or 
     undo it if you know the coordinates were transformed; then to find 
     all transformations based on a subset of approved ones; then to 
     subset using the polygon to pick one, preferring direct transforms 
     (or potentially using accuracy but I do not see that as powerful and 
     having some other issues more as last decider).
     I cannot think of many cases an operator would approve two transformations 
     in the same area, and then probably  marked as stepout. Another thing 
     here is if the operator acquires the data as-received/original in the 
     datum that they work the area, this actually is not an issue as no 
     transformation would then be executed (and given less weight to 3rd 
     party data, I mean operator data mainly for development but understand 
     it is wider). Hope this gives some useful idea how (I think) OSDU works.  
     There are many terms in OSDU as "context", "content", "master data", 
     "reference data", "domain values", "work product", "work product component"; 
     and then now also catalog and API and I don't think I get it all; but 
     I think it is important somehow to get some of these terms. 
     Brian Boulmay, is there a "dictionary" or "OSDU for dummies" 
     somewhere that describes how OSDU works?  I  started a geodesy 
     dictionary/glossary of terms we use (or perhaps better, we should 
     when writing apps), including their symbols and abbreviations, 
     meaning and source.  Does the OSDU have something like that for words 
     like above?
     * ***&rarr; Thomas Gehrmann [SLB]:**  _We can create a glossary in this place._
     * ***&rarr; Thomas Gehrmann [SLB]:**  _You are confirming the GDA94 GDA2020 challenge - and we are 
       suffering from this as we speak. It is a case for a 'selected' CT. 
       This is integrated in the UC2, but we need to work on the user experience.
       I see that you have provided a detailed strategy in 
       [POST 4](#bert-kampes-shell-ct-selection-post-4)._

[&rarr; Back to Table of Contents](#TOC)

## Steinar Vasshus [Equinor]
   1. I agree with Jin that point 2 and 3 is not needed in UC1. However, checking 
   that the EPSG code exist in the "Geodetic repository"  is needed. <br/>
   __Ref point 2/UC1:__ <br/> 
   Do we parse EB CRS to describe how the data was 
   converted from WGS84 to stored CRS initially? E.g. ED50, there are many 
   transformations used depending on area. So Transformation is important 
   part of ingestion. Data with projection EPSG:23031 may exist with one of 
   these transformations (may be more) EPSG:1613, EPSG:1612, EPSG:1311, 
   EPSG:1133 Survey ED16001 in the Barents sea have used transformation 
   EPSG:1134 which is not within valid AOI for the transformation. 
   Nevertheless the data must be tagged with the “wrong” transformation 
   in OSDU as the data was created using that transformation. <br/>
   __Ref point 4/UC1:__ <br/>
   For CRS, only namespace/naming system and code shall be stored with the data.
   Storing full CRSs with data makes it a data management problem in the future.
   Full CRS definitions are stored in the OSDU “Geodetic repository” maintained 
   by the geodesist. <br/>
   **&rarr; Thomas Gehrmann [SLB]:** _This has the consequence that the 
   Geodesy API gets tightly coupled to the specific Geodetic Repository.
   The current implementation is decoupled. If the full description is
   contained by the data the data stay self-contained and fully consumable 
   across data partitions/tenants/joint venture OSDU instances._
   1. __UC2:__ <br/>
   When defining transformation paths between two CRSs my suggestion is to 
   look at how PROJ defines this. PROJ uses a concept called [Transformation 
   Pipelines](https://proj.org/usage/transformation.html?#transformation-pipelines). 
   Is this something we could introduce here? Could Transformation pipelines be 
   stored in the “Geodetic repository”? I believe it's important to look 
   beyond current SLB workflows when we are defining a data centric OSDU with 
   regards to Geomatics. However, we should also look for ways of supporting
   SLB transitioning to a future OSDU geodetic repository.
   I'm going on holiday for the next weeks, and Branka Barisic will continue to 
   represent Equinor's voice in  this forum. <br/>
   **&rarr; Thomas Gehrmann [SLB]:** _Thank you for being open to a transition.
   The disadvantages of distributed, repeated CRS descriptions are understood. 
   The roadmap should address this and my suggestion is to acknowledge the
   ultimate authority of the Geodetic Repository and regard the self-contained
   CRS description attached to the data as a 'copy'._

[&rarr; Back to Table of Contents](#TOC)

## Bert Kampes [Shell]: Audit Trail - Post 1
   * I want to make an important point: <br/> __“Software shall create and retain 
     metadata records on any transactions that  manipulate coordinates. This 
     applies in particular to the recording of any coordinate transformations 
     that were applied to coordinates.”__ <br/>
     This is somewhat solved by associating a coordinate with a boundCRS, 
     though in general it is not clear if the
     operation was applied or not, neither what “WGS 84” means (it may be 
     difficult to get better than 2m horizontal accuracy this way).
   * For OSDU using late-binding this means that an “OperationsApplied” 
     property must be part of `AbstractSpatialLocation`. At the moment there 
     is a property `CoordinateTransformation` for that reason in 
     `AbstractSpatialLocation`. It should be able to hold a CTpath 
     (currently as concatenated operation) and it does not need to be “to WGS 84”.
     This property would be filled out with SRN "EPSG=1134" for the 
     `AbstractSpatialLocation` that holds the original loaded ED50 coordinates in 
     the example Steinar gives (because survey ED16001 in the Barents Sea 
     physically used it).  If the ED50 coordinates were the “native” coordinates 
     (e.g., if determined onshore relative to a monument or national GNSS service) 
     then the `CoordinateTransformation` with the loaded ED50 coordinates would 
     be empty (null). In that case the `AbstractSpatialLocation` that holds the 
     normalized WGS 84 coordinates should show `CoordinateTransformation` as 
     SRN "EPSG=1134" to provide the audit trail of the operation applied. <br/>
     If you know for sure that the operations was applied, then parsing an early 
     binding definition to obtain that information and store it in OSDU would 
     make sense. We do this at the moment with `CoordinateTransformation` using 
     the naming convention we apply (e.g., parse code 1241 for NAD27 to NAD83 
     out of “NAD27 / UTM zone 15N (ftUS) [1241_32065]”).
     * ***&rarr; Thomas Gehrmann [SLB]:**  _The OSDU version of 
     `AbstractSpatialLocation` does not have a `CoordinateTransformation`. 
     Neither is there a reference-data type for cartographic transformations._
     * ***&rarr; Thomas Gehrmann [SLB]:**  _When using the 'Geodesy API' in 
       its current incarnation, the response
       contains a textual audit trail (example from boundCRS `PSAD56 * DMA-Ven [4248,1209]` 
       to boundCRS `Trinidad
        1903 * EOG-Tto Trin / Trinidad Grid [30200,10085]`):_ <br/>
  `"operationsApplied": [`<br/>
  `  "transformation GCS_Provisional_S_American_1956 to GCS_WGS_1984 using PSAD_1956_To_WGS_1984_9; 19 points successfully transformed",`<br/>
  `  "transformation GCS_WGS_1984 to GCS_Trinidad_1903 using Trinidad_1903_To_WGS_1984_2; 19 points successfully transformed",`<br/>
  `  "conversion from GCS_Trinidad_1903 to Trinidad_1903_Trinidad_Grid; 19 points converted"`<br/>
  `]`<br/>

[&rarr; Back to Table of Contents](#TOC)

## Bert Kampes [Shell]:  Original coordinates - Post 2
   There is also a principle to retain the original coordinates (see also 
   [FrameOfReference](./FrameOfReference.md))
   1. Original coordinates, as received from the data supplier or data 
      source shall be retained or archived in all cases and available to the 
      software in recovery operations.
   1. Any coordinate transformations applied to coordinate data shall, when 
      possible, be applied to the original   coordinates, rather than coordinates 
      that have been transformed at an earlier stage in the data life cycle. <br/><br/>
      If the original is “WGS 84” then this is an ensemble of dynamic CRSs and we 
      cannot expect to get better than 1-2m accuracy. It could be dealt with 
      potentially to store the coordinate epoch
      and actual dynamic CRS such as ITRF2005. But recommended by IOGP is to 
      work in and store coordinates in a static CRS (in this case ETRS89 I 
      presume, but of course you want to work in ED50 offshore). We cannot 
      solve this better for ED50 data in legacy applications because the 
      metadata is not there.  In future one might ask for ETRS89 coordinates 
      from surveyor and transform those to ED50 to store as “original”, 
      with indication of the CT applied. <br/><br/>
      A similar case in US GOM would be requesting surveyed coordinates in 
      NAD83(2011)@2010.0 and storing/working
      projects in NAD27 (regulatory CRS/used for license definitions), 
      indicating NADCON CT EPSG::1241 was applied. “WGS 84” does not 
      enter the equation. 
* **&rarr; Thomas Gehrmann [SLB]:**  _Does this impact the system or is this
  'just' leading to a recommended practice? If we follow the recommended IOGP 
  practice, data should be transformed to a static CRS using the data's epoch. 
  This operation can only be executed if the epoch is known and the appropriate 
  CT is selected. At the moment the Geodesy API implementation is not capable 
  of doing this.<br/>
  Assuming we can transform to a static CRS, is it correct to say that from 
  then on, and particularly in [UC2](#use-case-2-local-map-generation), 
  the system stays with static CRSs? <br/> 
  Going back to the global map, [UC1](#use-case-1-global-map-visibility), 
  the current epoch should be used (from static 
  'native' CRS to dynamic WGS 84?_ 

[&rarr; Back to Table of Contents](#TOC)
 
## Bert Kampes [Shell]: QC on ingest - POST 3
   Referring again to 
   [FrameOfReference](./FrameOfReference.md). 
   This says: “Low Demand on Ingestion. It shall be possible to load data with 
   incomplete or entirely absent Frame of Reference information.”
   I would perhaps load data as draft, or into a staging database/lake, but not 
   to the OSDU corporate database. Unless  metadata is set that ensures the 
   data cannot be used and somehow it is ensured that there is follow up to 
   fix the data. The best way to ensure follow up is to block ingest. 
   <br/>
   <br/>
   We fix the data before or on ingest (with goal of automated ingest). 
   If the CRS is missing or not clear, or the CT
   that comes with the data is not in the list of approved CTs SDU, then 
   we block ingest. (rather than creating the CT automatically from the 
   definition of the incoming data set). 
   <br/>
   **&rarr; Thomas Gehrmann [SLB]:** _The OSDU ingestion pipeline may not always
   load into OSDU data schemas directly (this is different from  OSDU R2 and 
   SDU I presume). Nevertheless, the reference mechanism should be the same.
   Incomplete references cause e.g. the normalization to fail. In 
   [UC1](#use-case-1-global-map-visibility) this is 
   [step 6](#uc1-6-uc2-34-consumed-by-geodesy-api). I addition, data quality 
   rules can be set up using the OSDU [DataQuality](./DataQuality.md) model.
   For the benefit of simplifying this scoped task, I suggest to defer this
   to data quality management and curation._
   <br/><br/>
   We take that a step further. If data is manually loaded we ask the loader to
   set the CRS and possible the CT (that was applied) associated with the data. 
   The geodesy API then checks if the (polygon) area of use is appropriate for 
   the data. Either it is inside of the polygon, inside of the bbox, close to 
   the bbox (~150km), or far away.  This then generates a QC message such as 
   “ERROR: far away”; or “WARNING: non in polygon but close”. Then the UI may 
   say “are you sure you want this data? It is outside of the area of normal 
   use for this CRS”.  The generated remark is stored with the 
   `AbstractSpatialLocation` QCRemarks string array (whether manually 
   loaded or automatically ingest going through the same QC module) and 
   applications in the platform should expose this information to end-users.
   <br/><br/>
   Referring to Steinar’s case 
   * If EPSG::1134 (valid onshore only) was used 
   on purpose and in accordance with the    operator’s desires then it should 
   be loaded.  It may be the operator needs to associate its Usage in the 
   OSDU catalog (i.e., associate the operator's scope and extent (bbox and 
   polygon) in ISO19111) to CT 1134 and draw the polygon bigger to allow 
   normal usage and the geodesy API to find it, if that is what is desired.
   * If it was incorrectly using CT 1134, and undesired, then it gets caught on 
   ingest, and your geodesy team undoes the  incorrect transformation and 
   redoes it with an approved transformation (or make a QC remark if it 
   is only 1m for a 3D and not relevant).
   ![EPSG 1134 Area Of Use](./_diagrams/EPSG_1134.png)
   I could imagine a geodesy admin tool flag whether to block or enable the 
   system to create geodetic definitions.
   Note also The `AbstractSpatialLocation` currently uses a string and not a 
   string array for QCRemarks. <br/>
   **&rarr; Thomas Gehrmann [SLB]:** _Changed to string array:_
   [AbstractSpatialLocation.CoordinateQualityCheckRemarks](../../Authoring/abstract/AbstractSpatialLocation.1.0.0.json#L32)
   <br/><br/>
   **&rarr; Thomas Gehrmann [SLB]:** _You are making an important point,
   which hasn't been explored enough. There are two cases in the scenario 
   'EPSG:1134 is incorrect':_
     * _The data have been subject to the EPSG:1134 transformation (e.g. 
       data were originally delivered based on WGS 84, then transformed to
       ED50 with EPSG:1134). This history was not captured in a machine 
       readable form. The only contextual information is the 'current' CRS
       bound to EPSG:1134.<br/>
       To correct this mistake, the data must undergo a correction operation
       EPSG:1134 &rarr; EPSG:4326 &rarr; EPSG:1612 in the Barents Sea example._
     * _If the data were simply loaded incorrectly into the source system then
       The correction operation is simply to swap out the CRS reference 
       BoundCRS-EPSG:23031-EPSG:1134 with BoundCRS-EPSG:23031-EPSG:1612.
       <br/>
       I do not see any way to address this in a post-ingestion data correction
       procedure - or a correction prior to ingestion. Alternative CRS 
       definitions in the catalog and the Geodesy API for coordinate correction
       operations are in the proposed system. We only lack the data manager 
       application to trigger the operations._

[&rarr; Back to Table of Contents](#TOC)
   
## Bert Kampes [Shell]: CT Selection - POST 4 
   Responding to footnote 4 in the UC document; whether automatic selection of 
   the CT is possible, and whether it  requires human intervention.

   Let’s start by saying that in general it is possible. Key is to limit the 
   Operator approved CTs as subset considered, and to use the (Operator defined) 
   polygon Area of Use for the CT.

   But if there are two CTs, both with same or overlapping area, and essentially 
   a random decision by the operator to  use a specific CT for the particular 
   block, then (obviously) the computer cannot correctly pick the CT.

   But the same holds for early binding. The Data Loader has to make the 
   decision on load to bind the data to a CT, following some rules, like knowing 
   which CT is used. And if the original data comes from a legacy application that 
   is now in the OSDU platform, then the CoordinateTransformation should be set 
   probably, as described in earlier separate response.

   It is possible we add a “CT to WGS84” (to the mapping/normalization CRS) 
   to `AbstractSpatialLocation` – which can be  empty, then auto; can be filled 
   then used. But separates it from AppliedOperation or the “WGS 84 hub” for 
   delivering the data in a different CRS (e.g., ED50 to ETRS89 or GDA94 to GDA2020).

   As API functions I’d consider “/convert/points” which would automatically apply 
   the best CT (if there is at least 1), and “ct/select_best” which may return 2 
   in order (such that an UI could pop up a decision dialog, or a trail could be made).

   As algorithm I’d consider:
   1. Respect a previously applied CT, or force requested CT to be applied
      1. Apply CTpath to undo “operations_applied” even if it does not go to the 
         target CRS (i.e., if the coordinates are not original and a previously 
         applied CT needs to be undone). In that case, first the applied operations 
         are undone, then a CT path to target
         is sought (if during the undoing of a path the target CRS is hit, then stop).
      1. Apply CTpath if it is given (i.e., force operation as requested, overriding 
         auto- selection)
   1. Prefer a direct CT (single step from src to tgt)
      1. Find all direct CTs between source (potentially the CRS after 
         “operations_applied” have been undone) and target
         CRS (assume all reversible).
      1. Limit the CTs to the Preferred CTs as configured by Operator.
      1. Based on the min/max (lat,lon) of the data to be transformed, 
         assign each CT “inside polygon”, “inside bbox”, “close (within a 
         150km buffered bbox)”, “far away”.
   1. Filter out all CTs which are “far away”
      1. If there is at least one CT left, rank the “best” one based on proximity:
         Iterate over each group (in order “in poly”, “in bbox”, “close”) and sort 
         its members.
         1. First on closest proximity (closest first); distance between 
            centroid of CT AoU polygon to centroid
            of data (may be weighted, i.e., the averaged lat and average lon))
         1. Then on size of CT AoU BBOX (smallest area preferred)
         1. Then on CT accuracy (lower (i.e., better) accuracy preferred)
         1. Then on CT name (alphabetically, prefer last in alphabetic order)
   1. If a CT operation must be applied then use the highest ranking in the highest 
      group. If no calculations were requested, return the CT or CTs from the 
      highest group.
   1. Else (if no direct) <br/> 
      try to find a CT path by daisy chaining CTs (multiple steps from src to tgt)
      Find all daisy chained CTs that can be constructed through a hub.
      1. Limit to CTs that are approved by Operator.
      1. For performance, use WGS 84 as the hub CRS.
      1. Limit daisy chain to 2 steps.
      1. Assign each CT to a group as above
      1. filter out all CTs that are “far away”
   1. If there is at least one CT left, rank the “best” one based on proximity: <br/>
      1. Rank daisy chain CTs in 6 combination groups ordered as “poly-poly”, 
         “poly-bbox”, “bbox-bbox”, “poly-close”, “bbox-close”, “close-close”.
      1. Iterate over each group (in order) and sort its members similar to above
         1. Proximity: set daisy chain distance as the max of the steps; then 
            rank from low to high
         1. The other criteria do not matter, also not above, the first one will 
            decide the ranking really)
      1. If a CT operation must be applied then use the highest ranking in the 
         highest group. If no calculations were requested, return the CT or CTs from the highest group.
   1. Else throw exception/return error
      1. Error out for client to gracefully handle the exception (or potentially, 
      apply or suggest a “far away” or a non-Operator approved CT).
      
Though there are choices in the above that may be discussed or hotly debated. 
The point is that in any case there is an audit trail and the action is exposed 
and visible and can be undone. In many cases the Operator will have 1 CT per area 
or project. For general normalization for analytics and machine learning an 
automated decision seems OK. For ingest and delivery, perhaps 99% goes automatic, 
but some cases are kicked out to be resolved by a second tier loader or specialist.
Applications in the OSDU platform may store the CT to be used between datums as 
part of their application configuration, or may be specified in OSDU within a 
business hierarchy or in a collaboration space used to setup delivery; whence 
automatic selection is not needed. 

**Note:** <br/>
A special case exists for conversion with a gridfile based method (NTv2, NADCON) 
on datasets that are outside the spatial extent of (valid) shifts recorded in the 
grid file (including holes). A solution may be to clip the data, or to apply 
the shift at the edge to the whole dataset, depending on view port of project 
area setup in the application (i.e., this works well for example loading a 
global basin dataset into a local interpretation view, and likely is also 
adequate for loading a long 2D seismic line).

A dataset should be transformed using a single CT and not parts of the dataset with different CTs.
**********
I am not familiar with Apache SIS or PROJ. SIS has good documentation and 
explanations. [Proj website](https://proj.org/) has a 
[pdf of the library](https://raw.githubusercontent.com/OSGeo/proj.4/gh-pages/proj.pdf) . 
Referring to this pdf document, I had a look at section 7.5 on page 313 
describing the algorithm it uses for proj_create_crs_to_crs. My comments 
on the method are that 
1. It would become much more powerful/simple if the 
   database of CTs would be subset to Operator approved CTs (because for many 
   datums there would only be 1); 
1. Polygon areas do not seem to be used, 
   which maybe I missed when the candidates are filtered first, because they 
   must be – it makes no sense to pick the most accurate one if it is not for 
   the area where the data is in; 
1. Sorting seems based on accuracy, which 
   should be a last criterion, not first, because consistency is more important.
   
**&rarr; Thomas Gehrmann [SLB]:** _Thank you Bert. I wonder whether a more primitive 
approach can get us running earlier:_
* [UC1 Global Map](#use-case-1-global-map-visibility) is covered 'good enough' 
  with the Bound CRS. I would consider 
* [UC2 Local Map](#use-case-2-local-map-generation) will greatly benefit from 
  using direct transformations. If we associate a look-up table for <br/>
  `source CRS, map CRS` &rarr; `direct CT` <br/>
  and gave the geodesist the chance to populate this table - is that acceptable?
  Generally the list should be fairly short given scoped context of the local map.
  With Bound CRS in use, the fallback/default could be <br/>
  `DataBound_CRS.CT` &rarr; `WGS 84` &rarr; `MapBound_CRS.CT` <br/>
  as concatenated CT.

[&rarr; Back to Table of Contents](#TOC)