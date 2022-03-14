<a name="TOC"></a>**Table of Contents**

[[_TOC_]]

# EpsgManifestGenerator

This non-commercial Python utility allows to create `CoordinateReferenceSystem` and `CoordinateTransformation`
reference-value manifest records. The source code is located in this sub-folder, i.e., `./Resources/IOGP`. The code is
independent of the environment of the reference-values repository and does not require GitPython.

## Installation

Installing Python package requirements (assuming you start with the repository root):

````shell
cd ./Resources/IOGP
pip install -r requirements.txt
````

## EPSG Repository

By default, the script makes requests to the EPSG GeoRepository URL `https://apps.epsg.org/api/v1/`, but requests can be
re-directed by specifying the `-url` option. Make sure the URL ends with a `/`.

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

[Back to TOC](#TOC)

## Running EpsgManifestGenerator

It is assumed that the current working directory is `./Resources/IOGP` relative to the repository root.

The following command provides the help:

```shell
python EpsgManifestGenerator.py -h
usage: EpsgManifestGenerator.py [-h] [-crs CRS] [-trf TRF] [-ebcrsname EBCRSNAME] [-code_space CODE_SPACE] [-url URL] [-source SOURCE] [-start_from START_FROM] [-save_after SAVE_AFTER]

Given a an EPSG code or codes, create a late-bound CRS (only -crs defined) or a transformation (only -trf defined) or an early-bound CRS, binding -trf to -crs.The GeoRepository url is defaulted to https://apps.epsg.org/api/v1/

optional arguments:
  -h, --help            show this help message and exit
  -crs CRS              The EPSG code of the CRS
  -trf TRF              The EPSG Code of the Transformation
  -ebcrsname EBCRSNAME  The name of the BoundCRS. Only meaningful if both -crs and -trf are set. Default: BoundCRS name is set according to EPSG recommendation.
  -code_space CODE_SPACE
                        The Code space for non-EPSG data
  -url URL              The url to the GeoRepository API (including a trailing "/").
  -source SOURCE        the absolute path to the standard workbook with geospatial definitions. Only active without -crs and/or -trf options.Default: CRS_CT_EBCRS_list_OSDU.xlsx
  -start_from START_FROM
                        Skip this number of rows (the count combines CRS, CT, BoundCRS sheet rows).
  -save_after SAVE_AFTER
                        Records get merged; save after N created records.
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

## Output

The resulting items are added to the manifest files:
* [`CoordinateReferenceSystem.1.0.0.json`](Manifests/reference-data/CoordinateReferenceSystem.1.0.0.json)
* [`CoordinateTransformation.1.0.0.json`](Manifests/reference-data/CoordinateTransformation.1.0.0.json)

Note that there are interdependencies between the manifests above. The OSDU reference-value `ManifestGenerator.py` on the
root level of this repository runs a merging and sorting process such that the base CRSs are created/ingested first,
then transformations, then bound CRSs. `ManifestGenerator.py` creates the final, ordered catalog content
in [CRS_CT.json](../../Manifests/reference-data/LOCAL/CRS_CT.json)

[Back to TOC](#TOC)
