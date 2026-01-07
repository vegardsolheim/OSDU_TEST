<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# EpsgManifestGenerator

This non-commercial Python utility allows to create `CoordinateReferenceSystem` and `CoordinateTransformation`
reference-value manifest records. The source code is located in this sub-folder, i.e., `./ReferenceValues/Resources/IOGP`. The code is
independent of the environment of the reference-values repository and does not require GitPython.

## Installation

Installing Python package requirements (assuming you start with the repository root):

````shell
cd ./Resources/IOGP
pip install -r requirements.txt
````
## Environment settings

Before the data are ready to be loaded, the manifest files need to be adapted to the target OSDU environment. The
following table explains the values. If the environment settings are absent, the placeholder values are inserted
instead. These can later be adapted to multiple deployments by text-replacing the placeholders globally, e.g. in a text
editor. These placeholders can either be replaced by their true values when the manifests are generated or during ingestion. To replace these placeholders when running the ``EpsgManifestGenerator``, you just have to set them as environment variables, and the ``EpsgManifestGenerator`` will automatically replace them. The manifest file(s) will then be ready for ingestion.



| Placeholder                 | Environment Variable      | Example                           | Description                                                                                                     |
|-----------------------------|---------------------------|-----------------------------------|-----------------------------------------------------------------------------------------------------------------|
| `{{NAMESPACE}}`             | `SRN_NAMESPACE`           | `your-data-partition-id`               | The first part of the record id, typically the data partition id.                                               |
| `{{DATA_OWNERS_GROUP}}`     | `DATA_OWNERS_GROUP`       | `reference-value-owners@osdu.com` | The data owner group id in the ACL.                                                                             |
| `{{DATA_VIEWERS_GROUP}}`    | `DATA_VIEWERS_GROUP`      | `everybody@osdu.com`              | The data viewers group id in the ACL.                                                                           |
| `{{ISO_3166_ALPHA_2_CODE}}` | `ISO_3166_ALPHA_2_CODE`   | `US`                              | Used in the `otherRelevantDataCountries` property in the `legal` structure.                                     |
| `{{LEGAL_TAG}}`             | `LEGAL_TAG`               | `SomeLegalTag`                    | The legal tag associates the settings for legal compliance, see Compliance system service.                      |


### Environment variables for the GeoRepository

The `EpsgManifestGenerator` has functionality for requesting an access token from the GeoRepository. To configure the application to interact with the GeoRepository, you need to set the following environment variables:

- `GEOREPOSITORY_URL`: The base URL of the GeoRepository API. This is the endpoint that the application will use to make requests to the GeoRepository.
- `GEOREPOSITORY_CLIENT_ID`: The client ID provided to you by the GeoRepository. This is used to authenticate the application with the GeoRepository API.
- `GEOREPOSITORY_CLIENT_SECRET`: The client secret associated with your client ID. It is used in conjunction with the client ID to authenticate requests.

#### Setting Environment Variables

You can set these variables in your environment before running the application. The way to set environment variables may depend on your operating system. If `NAMESPACE`, `DATA_OWNERS_GROUP`, `DATA_VIEWERS_GROUP`, `ISO_3166_ALPHA_2_CODE`, or `LEGAL_TAG` are not set, the placeholders presented in the table under [Environment settings](#environment-settings) will be used. Here are some examples: 

**Add the enivornment variables to a ".env" file**

You can create a `.env` file in the same directory where the `EpsgManifestGenerator` script is located. Python will then be able to pick it up automatically. Add the following lines to the `.env` file:

```sh
NAMESPACE=your-data-partition-id
DATA_OWNERS_GROUP="reference-value-owners@osdu.com"
DATA_VIEWERS_GROUP="everybody@osdu.com"
ISO_3166_ALPHA_2_CODE=US
LEGAL_TAG=SomeLegalTag
GEOREPOSITORY_URL=https://your-georepository-api-url
GEOREPOSITORY_CLIENT_ID=your-client-id
GEOREPOSITORY_CLIENT_SECRET=your-client-secret
```



**For Unix-based systems (Linux/macOS)**:

You can set the environment variables temporarily in your current terminal session by using the export command:

```sh
export NAMESPACE=your-data-partition-id
export DATA_OWNERS_GROUP="reference-value-owners@osdu.com"
export DATA_VIEWERS_GROUP="everybody@osdu.com"
export ISO_3166_ALPHA_2_CODE=US
export LEGAL_TAG=SomeLegalTag
export GEOREPOSITORY_URL='https://your-georepository-api-url'
export GEOREPOSITORY_CLIENT_ID='your-client-id'
export GEOREPOSITORY_CLIENT_SECRET='your-client-secret'
```
**For Windows**:
```sh
set NAMESPACE=your-data-partition-id
set DATA_OWNERS_GROUP="reference-value-owners@osdu.com"
set DATA_VIEWERS_GROUP="everybody@osdu.com"
set ISO_3166_ALPHA_2_CODE=US
set LEGAL_TAG=SomeLegalTag
set GEOREPOSITORY_URL=https://your-georepository-api-url
set GEOREPOSITORY_CLIENT_ID=your-client-id
set GEOREPOSITORY_CLIENT_SECRET=your-client-secret
```

or manually defined them in your operating system. 



## EPSG Repository

By default, the script makes requests to the EPSG GeoRepository URL `https://apps.epsg.org/api/v1/`, but requests can be
re-directed by specifying the `-url` option. Make sure the URL ends with a `/`. If the GeoRepository is hosted in the cloud
or off-site, an authentication token may be needed in order to authorize requests.

The script chases dependencies, i.e. a projected CRS will refer to a BaseCRS, which is a dependency. This dependency
will be added to the catalog automatically. To avoid unnecessary requests, the script will save the responses per
request `id` and requested type in the .http_cache folder.

> **Note:** When EPSG publishes a new version, the cache must be deleted so that the requests go directly to the EPSG
> GeoRepository on the first request.

The OSDU convention is to use well-known text (WKT) in Esri dialect (aka. WKT1 or Esri WKT). This is done to stay
backwards compatible to legacy systems. EPSG Codes are currently explicitly translated into Esri WKT using the mappings
in the following JSON dictionaries:

* [Geographic CRSs](EPSG/WKT_LookUp/gcs_pdf_10.9.json)
* [Projected CRSs](EPSG/WKT_LookUp/pcs_pdf_10.9.json)
* [Transformations](EPSG/WKT_LookUp/gtf_pdf_10.9.json)
* [Vertical CRSs](EPSG/WKT_LookUp/vcs_pdf_10.9.json)
* [Vertical Transformations](EPSG/WKT_LookUp/vtf_pdf_10.9.json)

These resources are derived
from [Esri resources](https://developers.arcgis.com/rest/services-reference/enterprise/using-spatial-references.htm),
which are sometimes contradicting EPSG definitions. Such contradictions and other definitions can be injected in

* [OSDU override definitions](EPSG/WKT_LookUp/OSDU_Overrides.json)

In addition to Esri WKT, the EpsgManifestGenerator also retrieves **OGC WKT2** (ISO 19162) directly from the GeoRepository API. This modern, standardized WKT format is stored in the `OGCWellKnownText2` property of both `CoordinateReferenceSystem` and `CoordinateTransformation` records. OGC WKT2 provides a more complete and unambiguous representation of CRS definitions compared to the legacy Esri WKT format.

The OGC WKT2 values are cached locally in the `.http_cache/OgcWktCache` folder to avoid redundant API requests.

[Back to TOC](#TOC)

## Running EpsgManifestGenerator

It is assumed that the current working directory is `./ReferenceValues/Resources/IOGP` relative to the repository root.

The following command provides the help:

```shell
python EpsgManifestGenerator.py -h
usage: EpsgManifestGenerator.py [-h] [-url URL] [-token TOKEN] [-doRequestToken] [-doAnyCRSs DOANYCRSS] [-doWgs84CRSs DOWGS84CRSS] [-doCTs DOCTS]
                                [-doBoundCRSs DOBOUNDCRSS] [-doDynamicWKT] [-noMerge] [-doNotReduceBadekas] [-lfn LOGFILE_PATH] [-lfl FILE_LOG_LEVEL] [-lsl SCREEN_LOG_LEVEL] [-crs CRS] [-trf TRF] [-ebcrsname EBCRSNAME]
                                [-code_space CODE_SPACE] [-source SOURCE] [-start_from START_FROM]
                                [-save_after SAVE_AFTER] [-check] [-workbook] [-doAddAliases] [-aliasNamingSystems ALIASNAMING] [-includeDeprecated]

The EpsgManifestGenerator creates or augments OSDU reference data manifests for CoordinatedReferenceSystem (CRS)
and CoordinateTransformation (CT) while retrieving from an EPSG standard GeoRepository service. If the GeoRepository is
hosted in the cloud or off-site, an authentication token may be needed in order to authorize requests. Different
operational modes are available: 1) via keyword queries against CRSs, BoundCRSs and CTs; 2) via a workbook
containing the CRS, CT and BoundCRS specifications for the 'desired catalog'; or 3) given individual EPSG code
or codes, to create a late-bound CRS (only -crs defined) or a transformation (only -trf defined) or an early-
bound CRS, binding -trf to -crs.The GeoRepository url is defaulted to https://apps.epsg.org/api/v1/

optional arguments:
  -h, --help            show this help message and exit
  -url URL              The url to the GeoRepository API (including a trailing "/").
  -token TOKEN          Authentication token generated for the GeoRepository API using a client ID
                        and client secret.
  -doRequestToken       If enabled, EpsgManifestGenerator will request an access token from the GeoRepository using an authentication class.
                        Requires "GEOREPOSITORY_URL", "GEOREPOSITORY_CLIENT_ID", and "GEOREPOSITORY_CLIENT_SECRET" to be set as environment variables.
  -doAnyCRSs DOANYCRSS  Create any CRSs as defined in the GeoRepository - requires a value "*" for all or a
                        keyword search query value. Caution: this option creates a large number of records
                        unless, e.g., a narrow code range is specified via the keyword query. An absent
                        -doAnyCRSs argument does not alter the catalog result.
  -doWgs84CRSs DOWGS84CRSS
                        Create WGS 84 based CRSs as defined in the GeoRepository - requires a value "*" for all
                        or a keyword search query value.An absent -doWgs84CRSs argument does not alter the
                        catalog result.
  -doCTs DOCTS          Create CoordinateTransformation (CT) as defined in the GeoRepository - requires a value
                        "*" for "all" or a keyword search query value. An absent -doCTs argument does not alter
                        the catalog result.
  -doBoundCRSs DOBOUNDCRSS
                        Create BoundCRSs as defined in the GeoRepository - requires a value "*" for "all" or a
                        keyword search query value. An absent -doBoundCRSs argument does not alter the catalog
                        result.
  -doDynamicWKT         By default the EpsgManifestGenerator uses lookup tables to extract ESRI WKT for both CRSs and CTs. 
                        If the lookup fails, then WKT is dynamically generated. The option “-doDynamicWKT” forces dynamic generating of WKT for all entities, never using the lookup tables.

  -noMerge              By default, the EpsgManifestGenerator will sort and merge the CRS and CT manifests into a single file.
                        It sorts it in such a way that the base CRSs are ingested first, followed by the transformations, and finally the bound CRSs. 
                        This ensures referential integrity. The file is named "CRS_CT.json" and is placed in "IOGP/Manifests/reference-data/". By adding the "-noMerge" argument, merging will not happen.

  -doNotReduceBadekas
                        By default, the EpsgManifestGenerator will reduce the 10-parameter Molodensky-Badekas transformation to a 7-parameter Helmert.
                        This is because this method is not supported by Apache SIS. The reduction to an equivalent 7 parameter will happen for the methods 
                        "Molodensky-Badekas (CF geog2D domain) (EPSG:9636)" and "Molodensky-Badekas (PV geog2D domain) (EPSG:1063)".
                        By adding the "-doNotReduceBadekas" argument, the reduction will NOT happen, and the original 10 parameteres transformation will be preserved.

  -lfn LOGFILE_PATH     Set the path/file name of a logging file. If defined, a log file will be created.
  -lfl FILE_LOG_LEVEL   Set the logging level of the logfile. Default is "DEBUG". Supported levels: ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
  -lsl SCREEN_LOG_LEVEL Set the logging level of the screen. Default is "INFO". Supported levels: ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
  -crs CRS              Single CRS catalog augmentation; the EPSG code of the CRS
  -trf TRF              Single CT catalog augmentation; the EPSG Code of the Transformation
  -ebcrsname EBCRSNAME  Only meaningful when both -crs and -trf arguments are set. The name of the BoundCRS is set according to
                        EPSG recommendation.
  -code_space CODE_SPACE
                        The Code space for non-EPSG data, unless specified via GeoRepository
  -source SOURCE        the absolute path to the standard workbook with geospatial definitions. Only active
                        without -crs and/or -trf options.Default: CRS_CT_EBCRS_list_OSDU.xlsx in the OSDU
                        folder, which also defines the expected workbook format.
  -start_from START_FROM
                        Only with used in combination with -source. Skip this number of rows (the count combines
                        CRS, CT, BoundCRS sheet rows). Default 0.
  -save_after SAVE_AFTER
                        Only with used in combination with -source. Records get merged; save after N created
                        records. For large catalogs intermediate merge operations take some time. Default: 2500.
  -check                Cross-check catalog content against the desired catalog. Only active with -source and
                        without -crs and/or -trf options. Default False.
  -workbook             DEPRECATED: Transfer definitions to the workbook, default False.
  -doAddAliases         Add aliases to CRS and CT records that are available in the GeoRepository. Default False.
  -aliasNamingSystems ALIASNAMING
                        Comma-separated list of alias naming systems to include.
                        Can use names (e.g., "ESRI,EPSG alias") or codes (e.g., "90000000,7301") or a mix of both.
                        If not specified, all available aliases in GeoRepository are included when -doAddAliases is set.
  -includeDeprecated    Include deprecated records (InactiveIndicator=true) in the output.
                        By default, deprecated records are not included in the final manifest,
                        except those referenced by non-deprecated records to preserve referential integrity.
```

[Back to TOC](#TOC)

### Single Item Augmentation

It is possible to augment the manifests by single elements (keeping the rest unchanged). With this option it is possible to create add
1. a late-bound or unbound `CoordinateReferenceSystem` by EPSG standard code, e.g., EPSG 23031 "ED50 / UTM zone 31N"<br>
   `python EpsgManifestGenerator.py -crs 23031`
   > `Created CRS 1 of 1: "ED50 / UTM zone 31N"`
2. a `CoordinateTransformation` by EPSG standard code, e.g., EPSG 1613 "ED50 to WGS 84 (24)"<br>
   `python EpsgManifestGenerator.py -trf 1613`
   > `Created TRF 1 of 1: "ED50 to WGS 84 (24)"`
3. a bound CRS by supplying a `CoordinateReferenceSystem` EPSG code, a `CoordinateTransformation` EPSG code and optionally a name, e.g.,<br>
   `python EpsgManifestGenerator.py -crs 23031 -trf 1613 -ebcrsname "ED50 * EPSG-Nor S62 2001 / UTM zone 31N (id=23031024) [23031,1613]" -code_space MyOSDU`
   > `Created CRS 1 of 3: "ED50 / UTM zone 31N"`<br>
   > `Created TRF 2 of 3: "ED50 to WGS 84 (24)"`<br>
   > `Created BoundCRS 3 of 3: "ED50 * EPSG-Nor S62 2001 / UTM zone 31N (id=23031024) [23031,1613]`

[Back to TOC](#TOC)

### Complete Catalog Processing

Running the EpsgManifestGenerator without `-crs` and `-trf` option switches to parsing an Excel workbook in a particular
format and layout. The default Excel workbook is
located [OSDU/CRS_CT_EBCRS_list_OSDU.xlsx](OSDU/CRS_CT_EBCRS_list_OSDU.xlsx). The latter defines the expected layout.

The default workbook can be overridden by specifying the `-source` with the path to the desired workbook.

> **Note:** Running this option will creat a large number of requests to the GeoRepository during the first execution
> or after `.http_cache` deletion. The script is **_not error tolerant_**. If any request times out, the script will
> exit with an error and will have to restart. This is usually harmless as the cache will be built up again and the requests reduce over time.

The `-save_after` and `-start_from` reduce the number of times the results are saved to the catalog file(s). Generally
the defaults don't have to be changed.

[Back to TOC](#TOC)

## GeoRepository based Population

Other useful ways to populate the CoordinateReferenceSystem and CoordinateReferenceSystem catalogs is to rely on the
RESTful GeoRepository service API. The following options are available

### -doAnyCRSs (with keyword query)

This argument transfers any CRSs in the `CoordRefSystem` category matching the keyword query.

> 1. Example: `-doAnyCRSs "[code]>23027+[code]<23039"` for a code range query - but any keyword queries are permitted.
> 2. Example: `-doAnyCRSs "*"` for all defined `CoordRefSystem` - **Warning:** this creates a large catalog.

### -doWgs84CRSs (with keyword query)

This argument transfers any CRSs in the `CoordRefSystem` category, which have WGS 84 in their name and are either
EPSG 4326 or use EPSG 4326 as BaseCRS.

> 1. Example: `-doWgs84CRSs "[code]>32600+[code]<32661"` for a code range query - but any keyword queries are permitted.
> 2. Example: `-doWgs84CRSs "*"` for all WGS 84 based `CoordRefSystem`.

### -doCTs (with keyword query)

This argument transfers `Transformations` and `ConcatenatedOperations` into the catalog. The same keyword search is
applied to both transformation categories.

> 1. Example: `-doCTs "[code]>1611+[code]<1614"` for a code range query - but any keyword queries are permitted.
> 2. Example: `-doCTs "*"` for all `Transformations` and `ConcatenatedOperations` - **Warning:** this creates a large catalog.

### -doBoundCRSs (with keyword query)

This is perhaps the most useful of the keyword based query options in context of custom GeoRepository instances. The
public GeoRepository does not have any `BoundCoordRefSystem` defined and will not alter the catalog content.

> 1. Example: `-doBoundCRSs "[code]>400000000"` for a code range query - but any keyword queries are permitted.
> 2. Example: `-doBoundCRSs "*"` for all `BoundCoordRefSystem`.

### -doDynamicWKT

By default, EpsgManifestGenerator will use lookup tables to extract Esri Well Known Text (WKT). With this keyword argument, the WKT is dynamically generated for all coordinate reference systems (CRS) and coordinate transformations (CT). This eliminates the need to use look-up tables, ensuring an agreement between the definitions in the Georepository and in OSDU.
> 1. Example: `-doBoundCRSs "[code]>400000000" -doDynamicWKT`
> 2. Example: `-doBoundCRSs "*" -doDynamicWKT`

### -doAddAliases (with optional -aliasNamingSystems)

This argument enables the extraction of aliases from the GeoRepository and adds them to the `NameAlias` property of CRS and CT records. Aliases are alternative names for a CRS or CT, often provided by different organizations (e.g., ESRI).

By default, when `-doAddAliases` is set, all available aliases from the GeoRepository are included. You can filter which aliases to include by specifying one or more naming systems with `-aliasNamingSystems` as a comma-separated list. You can use either the naming system **name** or its **code** (or a mix of both).

Common EPSG naming systems:
| Name | Code |
|------|------|
| ESRI | 90000000 |
| EPSG alias | 7301 |
| EPSG abbreviation | 7302 |

> 1. Example: `-doAddAliases` to include all aliases from all naming systems.
> 2. Example: `-doAddAliases -aliasNamingSystems "ESRI"` to include only ESRI aliases (by name).
> 3. Example: `-doAddAliases -aliasNamingSystems "90000000"` to include only ESRI aliases (by code).
> 4. Example: `-doAddAliases -aliasNamingSystems "ESRI,EPSG alias"` to include aliases from multiple naming systems (by name).
> 5. Example: `-doAddAliases -aliasNamingSystems "90000000,7301"` to include ESRI and EPSG alias (by code).
> 6. Example: `-doAddAliases -aliasNamingSystems "ESRI,7302"` to mix names and codes (ESRI and EPSG abbreviation).

[Back to TOC](#TOC)

## Output

The resulting items are added to the manifest files:
* [`CoordinateReferenceSystem.1.json`](Manifests/reference-data/CoordinateReferenceSystem.1.json)
* [`CoordinateTransformation.1.json`](Manifests/reference-data/CoordinateTransformation.1.json)

Note that there are interdependencies between the manifests above. The OSDU reference-value `ManifestGenerator.py` on the
root level of this repository runs a merging and sorting process such that the base CRSs are created/ingested first,
then transformations, then bound CRSs. `ManifestGenerator.py` creates the final, ordered catalog content
in [CRS_CT.json](../../Manifests/reference-data/LOCAL/CRS_CT.json)

[Back to TOC](#TOC)

# Notes

This section describes the heuristics how `PreferredUsage` and `Extent`s are determined, in particular for BoundCRSs.

## PreferredUsage for items with multiple Usage records

In case more than one object in Usages merge the extents and concatenate name/descriptions for traceability. The
resulting bounding box includes all usage extents. The resulting extent is only for search purposes (bounding box). The
original Usages are taken as per GeoRepository but are not relevant to search.

<details><summary>Example for a PreferredUsage based on multiple objects in the Usage array <code>BoundProjected:EPSG::3106_EPSG::15779</code>.</summary>

```json
{
  "PreferredUsage": {
    "Extent": {
      "BoundingBoxEastBoundLongitude": 92.67,
      "BoundingBoxNorthBoundLatitude": 26.64,
      "BoundingBoxSouthBoundLatitude": 18.56,
      "BoundingBoxWestBoundLongitude": 88.01,
      "Description": "Multiple usages/extents merged [(Bangladesh - onshore. [3217]), (Bangladesh - onshore and offshore. [1041])]",
      "Name": "Multiple usages/extents merged [(Bangladesh - onshore [3217]), (Bangladesh [1041])]"
    },
    "Name": "Multiple usages/extents merged [(Bangladesh - onshore [3217]), (Bangladesh [1041])] (from coordinate reference system (same extent as transformation))",
    "Scope": {
      "Name": "Multiple usages/extents merged [(Engineering survey, topographic mapping. [1142]), (Oil and gas exploration and production. [1136])]"
    }
  }
}
```

</details>

## Population rules for BoundCRS PreferredUsage:

**_Case 1:_** If the extent bbox of the CRS is fully contained in the extent.bbox of the CT then use the CRS.bbox and
its extent.description. The preferred usage name contains `(from bound transformation)`.

<details><summary>Example for a BoundCRS which has a CRS box contained by the CT's bbox <code>BoundGeographic2D:EPSG::4202_EPSG::1108</code>.</summary>

```json
{
  "PreferredUsage": {
    "Extent": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 2575
      },
      "BoundingBoxEastBoundLongitude": 153.69,
      "BoundingBoxNorthBoundLatitude": -9.86,
      "BoundingBoxSouthBoundLatitude": -43.7,
      "BoundingBoxWestBoundLongitude": 112.85,
      "Description": "Australia - Australian Capital Territory; New South Wales; Northern Territory; Queensland; South Australia; Tasmania; Western Australia; Victoria.",
      "Name": "Australia - onshore"
    },
    "Name": "Australia - onshore (from bound transformation)",
    "Scope": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 1027
      },
      "Name": "Geodesy."
    }
  }
}
```

</details>

**_Case 2:_** If the extent.bbox of the CT is fully contained in the extent.bbox of the CRS then use the CT.bbox and its
extent.description. The preferred usage name contains `(from coordinate reference system)`.

<details><summary> Example for a BoundCRS which has a CT box contained by the CRS's bbox <code>BoundGeographic2D:EPSG::4209_EPSG::1113</code>.</summary>

```json
{
  "PreferredUsage": {
    "Extent": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 1276
      },
      "BoundingBoxEastBoundLongitude": 35.93,
      "BoundingBoxNorthBoundLatitude": -8.19,
      "BoundingBoxSouthBoundLatitude": -26.88,
      "BoundingBoxWestBoundLongitude": 19.99,
      "Description": "Botswana; Malawi; Zambia; Zimbabwe.",
      "Name": "Africa - Botswana, Malawi, Zambia, Zimbabwe"
    },
    "Name": "Africa - Botswana, Malawi, Zambia, Zimbabwe (from coordinate reference system)",
    "Scope": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 1027
      },
      "Name": "Geodesy."
    }
  }
}
```

</details>

**_Case 3:_** If they are identical, don't repeat yourself, don't concatenate. The preferred usage name
contains `(from coordinate reference system (same extent as transformation))`.

<details><summary> Example for a BoundCRS for which the  CRS and CT have the same <code>BoundGeographic2D:EPSG::4213_EPSG::15849</code>.</summary>

```json
{
  "PreferredUsage": {
    "Extent": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 2771
      },
      "BoundingBoxEastBoundLongitude": 14.9,
      "BoundingBoxNorthBoundLatitude": 16.7,
      "BoundingBoxSouthBoundLatitude": 12.8,
      "BoundingBoxWestBoundLongitude": 7.81,
      "Description": "Niger - southeast",
      "Name": "Niger - southeast"
    },
    "Name": "Niger - southeast (from coordinate reference system (same extent as transformation))",
    "Scope": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 1027
      },
      "Name": "Geodesy."
    }
  }
}
```

</details>

**_Case 4:_** BoundCRSs with overlapping extents of CRS and CT use bbox intersections; in this case concatenate names
and descriptions, however in a way that the related sources become traceable. The extent AuthorityCode is dropped.

<details><summary> Example for a BoundCRS where the CRS and CT extents overlap, <code>BoundProjected:EPSG::23031_EPSG::1311</code>.</summary>

````json
{
  "PreferredUsage": {
    "Extent": {
      "BoundingBoxEastBoundLongitude": 6.01,
      "BoundingBoxNorthBoundLatitude": 63.89,
      "BoundingBoxSouthBoundLatitude": 47.42,
      "BoundingBoxWestBoundLongitude": 0.0,
      "Description": "Description intersection between CRS and CT 'Europe - between 0\u00b0E and 6\u00b0E - Andorra; Denmark (North Sea); Germany offshore; Netherlands offshore; Norway including Svalbard - onshore and offshore; Spain - onshore (mainland and Balearic Islands); United Kingdom (UKCS) offshore.' (CRS) and 'Denmark - offshore North Sea; Ireland - offshore; Netherlands - offshore; United Kingdom - UKCS offshore.' (CT) [1634,2342]",
      "Name": "Extent intersection between CRS and CT 'Europe - 0\u00b0E to 6\u00b0E and ED50 by country' (CRS) and 'Europe - common offshore' (CT) [1634,2342]"
    },
    "Name": "Usage intersection between CRS and CT 'Europe - 0\u00b0E to 6\u00b0E and ED50 by country' (CRS) and 'Europe - common offshore' (CT) [6394,8232]",
    "Scope": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 1142
      },
      "Name": "Engineering survey, topographic mapping."
    }
  }
}
````

</details>

**_Case 5:_** BoundCRSs with non-overlapping extents contributed by CRS and CT - in this case take the CRS extent, but
note the fact in the PreferredUsage name: `(from coordinate reference system, no overlap with transformation)`.

<details><summary> Example for a BoundCRS where the CRS and CT do not overlap <code>BoundGeographic2D:EPSG::4201_EPSG::1104</code></summary>

````json
{
  "PreferredUsage": {
    "Extent": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 1271
      },
      "BoundingBoxEastBoundLongitude": 47.99,
      "BoundingBoxNorthBoundLatitude": 22.24,
      "BoundingBoxSouthBoundLatitude": 3.4,
      "BoundingBoxWestBoundLongitude": 21.82,
      "Description": "Eritrea; Ethiopia; South Sudan; Sudan.",
      "Name": "Africa - Eritrea, Ethiopia, South Sudan and Sudan"
    },
    "Name": "Africa - Eritrea, Ethiopia, South Sudan and Sudan (from coordinate reference system, no overlap with transformation)",
    "Scope": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 1027
      },
      "Name": "Geodesy."
    }
  }
}
````

</details>

[Back to TOC](#TOC)

## Support Spatial Discovery

The `CoordinateReferenceSystem` and `CoordinateTransformation` schema have been further extended with a
`data.Wgs84Coordinates` property containing GeoJSON FeatureCollections of type Polygon for normal bounding boxes and
MultiPolygon for extents crossing the
anti-meridian.

![AntiMeridian.png](../../ChangeLogs/M12/Illustrations/AntiMeridian.png)

<details><summary>Example for a BoundCRS with its bounding box crossing the anti-meridian <code>BoundProjected:EPSG::3851_EPSG::1565</code></summary>

```json
{
  "PreferredUsage": {
    "Extent": {
      "AuthorityCode": {
        "Authority": "EPSG",
        "Code": 3593
      },
      "BoundingBoxEastBoundLongitude": -171.2,
      "BoundingBoxNorthBoundLatitude": -25.88,
      "BoundingBoxSouthBoundLatitude": -55.95,
      "BoundingBoxWestBoundLongitude": 160.6,
      "Description": "New Zealand - offshore.",
      "Name": "New Zealand - offshore"
    }
  },
  "Wgs84Coordinates": {
    "type": "FeatureCollection",
    "features": [
      {
        "type": "Feature",
        "properties": {},
        "geometry": {
          "type": "MultiPolygon",
          "coordinates": [
            [
              [
                [
                  160.6,
                  -55.95
                ],
                [
                  180.0,
                  -55.95
                ],
                [
                  180.0,
                  -25.88
                ],
                [
                  160.6,
                  -25.88
                ],
                [
                  160.6,
                  -55.95
                ]
              ],
              [
                [
                  -180.0,
                  -55.95
                ],
                [
                  -171.2,
                  -55.95
                ],
                [
                  -171.2,
                  -25.88
                ],
                [
                  -180.0,
                  -25.88
                ],
                [
                  -180.0,
                  -55.95
                ]
              ]
            ]
          ]
        }
      }
    ]
  }
}
```

</details>

[Back to TOC](#TOC)

