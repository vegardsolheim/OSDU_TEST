@ECHO OFF
:: This batch file demonstrates how an Operator can use the Generator and Publisher to 
:: keep the OSDU instance aligned with their private GeoRepository.
:: It assumes the Operator Repository uses BoundCRS definitions and a scope with the 
:: word "Approved" in it such that a query returns only those desired manifests.

:: This program should be run in a virtual python environment (see separate instructions how to set that up).
:: It can be run from command line
:: Output is redirected using "python somefile.py (options) > generator_log.txt 2> generator_errors.txt
:: or Alternatively to redirect stdout and stderr to a single file    > log.txt 2>&1

:: This program cannot be run automatically (yet) because it requires a authentication token that must be obtained
:: from postman.  The token may time out in the time it takes to generate the manifest.
:: Hence this script is interactive, to generate the manifest manually with the Generator (does not require a token; 35 min runtime).
:: then to upload the data to OSDU with the Publisher (does require a token; uses airflow)

:: press 1 to run generator to create Manifests
:: press 2 to inspect files (generated Manifests)
:: press 3 to run publisher with -check option for publish
:: press 4 to run publisher with -check option for delete
:: press 5 to inspect the created file with -check
:: press 6 to run publisher to publish Manifests to OSDU
:: press 7 to run publisher to delete records from OSDU
:: press 8 to switch to CT (default is CRS)

:: START

:: Change directory to work dir (where EpsgManifestGenerator.py resides and this batch file may sit)
:: This is to run the Generator.
set WORKDIR=C:\ProgramData\OSDU\ReferenceValues\Resources\IOGP
cd %WORKDIR%
echo "Working directory: %WORKDIR%"

:: 0. Activate python virtual environment (named "osdu" in this example)
:: Only needed if this cmd terminal is not already in virtual environment
%USERPROFILE%\AppData\Local\Programs\Python\Python311\OSDU\Scripts\activate.bat


:: 1. Define some local variables (also note environment variables defined below, used by Generator)
:: GR URL requires a last forward slash
set GR_URL=https://georepository.operator.com/api/v1/
set OSDU_URL=https://osdu.instance.operator.com


:: 2. Get authentication token for Operator GeoRepository
echo "Get authentication access token for Operator GeoRepository..."
echo "This depends on operator setup if needed or not..."


:: 3. Prepare a new run of the Generator
:: Remove previous output files and http cache (to force sync with the GeoRepository)
:: If operator decides not to remove cache then only new entities will be fetch from Company GeoRepository

:: The characters / and : are removed and the character . and space is replaced with an underscore.
set mydate=%date:/=%
set mytime=%time::=%
set mytimestamp=%mydate: =_%_%mytime:.=_%

:: Rename existing folders
echo "Renaming folder Manifests/reference-data to Manifests/reference-data.%mytimestamp%"
move /Y Manifests/reference-data/ Manifests/reference-data.%mytimestamp%
echo "Renaming folder .http_cache to .http_cache.%mytimestamp%"
move /Y .http_cache .http_cache.%mytimestamp%


:: 4. Run the EpsgManifestGenerator as desired to output the desired manifests
:: Define environment variables picked up by EpsgManifestGenerator
:: partion_name in CRS record id, acl.owners, acl.viewers, legal.legaltags, legal.otherRelevantDataCountries
echo "Defining environment variables to substitute in generated Manifests..."
set SRN_NAMESPACE=osdu
set DATA_OWNERS_GROUP=data.rdm.owners@osdu.operator.com
set DATA_VIEWERS_GROUP=data.default.viewers@osdu.operator.com
set LEGAL_TAG=osdu-ReferenceData
set ISO_3166_ALPHA_2_CODE=US
echo NAMESPACE (SRN_NAMESPACE for record id partion): %SRN_NAMESPACE%
echo DATA_OWNERS_GROUP (for acl.owners):              %DATA_OWNERS_GROUP%
echo DATA_VIEWERS_GROUP (for acl.viewers):            %DATA_VIEWERS_GROUP%
echo LEGAL_TAG (for legal.legaltags):                 %LEGAL_TAG%
echo ISO_3166_ALPHA_2_CODE (for legal.otherRelevantDataCountries): %ISO_3166_ALPHA_2_CODE%

:: Command line options
echo "Running EpsgManifestGenerator..."
set CODESPACE=OPERATOR

:: Running the Generator will create and append to following output files: 
::   - Manifests/reference-data/CoordinateReferenceSystem.1.1.0.json and
::   - Manifests/reference-data/CoordinateTransformation.1.1.0.json
:: Some examples for manual testing:
::python EpsgManifestGenerator.py -url %GR_URL% -code_space %CODESPACE% -doBoundCRSs Approved+Abidjan
::python EpsgManifestGenerator.py -url %GR_URL% -code_space %CODESPACE% -crs 2165
:: python EpsgManifestGenerator.py -url %GR_URL% -code_space %CODESPACE% -doCTs Approved

:: Alternatively, combined in a single call:
echo "Creating CRS Manifests ./Manifests/reference-data/CoordinateReferenceSystem.1.1.0.json"
echo "Creating CT  Manifests ./Manifests/reference-data/CoordinateTransformation.1.1.0.json"
:: do not create all approved CTs.  That will also include vertical and engineering CRS transforms we don't want.
::python EpsgManifestGenerator.py -url %GR_URL% -code_space %CODESPACE% -doBoundCRSs Approved -doAnyCRSs "Approved vertical" -doCTs Approved
python EpsgManifestGenerator.py -url %GR_URL% -code_space %CODESPACE% -doBoundCRSs Approved -doAnyCRSs "Approved vertical"


:: 5. Run the EpsgManifestPublisher
:: 5a. Get authentication token for Operator GeoRepository
echo "Get authentication token for OSDU instance..."
echo "Not sure how with API.  Please set TOKEN manually for now in this batchfile..."
::set CLIENT_ID=605457357143-6h6uqunq67f53m9jeibn38gupd27bsfb.apps.googleusercontent.com
::set CLIENT_SECRET=RZsmDE6ebJ7OGu5Csvz151JA
::set HOSTNAME=%OSDU_URL%
::set Token-Fetch_URL=https://oauth2.googleapis.com/token
::set auth_url=https://accounts.google.com/o/oauth2/v2/auth
::set callback_url=https://developers.google.com/oauthplayground

:: Change folder to Publisher as working directory
cd EpsgManifestPublisher
echo "Running EpsgManifestPublisher for storing new or changed CRS records into OSDU..."
echo "Working directory: %WORKDIR%/EpsgManifestPublisher"
echo "Reading CRS Manifests from ../Manifests/reference-data/CoordinateReferenceSystem.1.1.0.json"
echo "Reading CRS Manifests from ../Manifests/reference-data/CoordinateTransformation.1.1.0.json"

echo "Ensure to set the access TOKEN here.  Obtain from postman and copy-and-paste here"
set TOKEN=eyJhbGciOiJSUzI1NiIsImtpZCI6IlNJTV9HbG9iYWxfMSIsInBpLmF0bSI6IndtcXMifQ.eyJzY29wZSI6WyJvZmZsaW5lX2FjY2VzcyIsIm9wZW5pZCJdLCJjbGllbnRfaWQiOiJmNGFmY2I5ODg4ZWI3OWY4NmY4ZDBlZGUzNTk3ODNmMCIsImlzcyI6Imh0dHBzOi8vc3NvLWRldi5zaGVsbC5jb20iLCJhdWQiOiJzc28tZGV2LnNoZWxsLmNvbSIsImNvdW50cnkiOiJVbml0ZWQgU3RhdGVzIG9mIEFtZXJpY2EiLCJMYXN0IE1vZGlmaWVkIjoiMjAyMzA3MjIwNjAxMjkuMjY4WiIsIm1haWwiOiJCZXJ0LkthbXBlc0BzaGVsbC5jb20iLCJhY2NvdW50TmFtZSI6IkJlcnQuS2FtcGVzIiwicmVmZXJlbmNlSW5kaWNhdG9yIjoiSVVWL1MvR0EiLCJnaXZlbk5hbWUiOiJCZXJ0Iiwic3VwZXJ2aXNvckVtYWlsIjoiTS5Cb21lcnNAc2hlbGwuY29tIiwiV29yayBMb2NhdGlvbiI6IkhvdXN0b24gLSBFUCBDZW50ZXIgQW1lcmljYXMiLCJDcmVhdGVkIjoiMjAxODA0MjQxMjMxNTQuODQ1WiIsIkNvbXBhbnkgTmFtZSI6IlNoZWxsIEludGVybmF0aW9uYWwgRXhwbG9yYXRpb24gYW5kIFByb2R1Y3Rpb24iLCJ1aWQiOiJVU0JLQUYiLCJTSU1TaGVsbEdJaUQiOiJVU0JLQUYiLCJzbiI6IkthbXBlcyIsIkVtcGxveWVlIFR5cGUiOiJTaGVsbCBFbXBsb3llZSIsIlNJTUlkZW50aXR5U3RhdHVzIjoiQWN0aXZhdGVkIiwiZXhwIjoxNjkwMTQ0MTk2fQ.ItT6pl-RpPLwV_KPXMsdlxm6DLLoepJpwYERFWVB_qsPdhPtuNz4UO7vP7_CGkmP4tgzByRrfysEADseeY-GUYyPROTMdQSwoolItkvJWo64ZTbyJT1tTJ_2VNeCPcoqS5q1pqDLgXJUjueoBO9oc3eHSI8w-mS-IhKI5GffybBnjJR6EEj8tP-1BlNFRPOmqLwrsnHTlplU_gZHH2xvqsquJhn5D8pk8gPC3Jg0PfJkLN0bCiZu8bEtgMEIz8eI56ITnoqlYB7UWNJCYe4CStYp2M1yq41Ln_6wr5Uivw2dPe58sL7DGS2KisKkc-N381cODUzgzpSXiAIgGE1jAg


:: It is assumed that any unwanted definitions have been purged from the OSDU instance.
:: (This can be done by running the Publisher once with the -delete method).

:: Commented out: example how to purge existing CRS and CT records.  
:: First use the -check option to generate Records/records.csv
:: python EpsgManifestPublisher -url %OSDU_URL% -token %TOKEN% -operation delete -data_type crs -check true
:: Alternatively make a list with operation publish and filter for rows that are blank in the manifest
:: python EpsgManifestPublisher -url %OSDU_URL% -token %TOKEN% -operation publish -data_type crs -check true

:: Then run the delete option omitting the -check to remove the records from OSDU:
:: python EpsgManifestPublisher -url %OSDU_URL% -token %TOKEN% -operation delete -data_type crs


:: Publish the Generated Manifest to OSDU instance:
python EpsgManifestPublisher.py -url %OSDU_URL% -token %TOKEN% -operation publish -data_type crs -check
echo "When running manually, please inspect file Records/records.csv"
echo "Running EpsgManifestPublisher for storing CT records..."
python EpsgManifestPublisher.py -url %OSDU_URL% -token %TOKEN% -operation publish -data_type crs

echo "Running EpsgManifestPublisher for storing CT records..."
python EpsgManifestPublisher.py -url %OSDU_URL% -token %TOKEN% -operation publish -data_type ct -check
python EpsgManifestPublisher.py -url %OSDU_URL% -token %TOKEN% -operation publish -data_type ct

echo "done..."
echo "Check logfile records.csv..."
echo "Check logfile records.csv..."
echo "Check airflow monitor for results..."

:: EOF.

