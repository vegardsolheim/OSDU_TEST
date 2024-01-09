<a name="TOC"></a>

[[_TOC_]]

# Domain Definitions

Domains and domain descriptions (definitions) are defined in the
[Domains-and-datatypes-Registry.xlsx](Domains-and-datatypes-Registry.xlsx) workbook, sheet name "CategoriesDefinition".
The description texts here represent the original definitions by the Documentation work-stream:

| Subject Area (L1)           | Definition             | Domain (L2)    | Domain (L2)            |
|-----------------------------|------------------------|----------------|------------------------|
| Main Domain Categories (L1) | L1 textual description | Subdomain (L2) | Subdomain descriptions |

## Official Domain Descriptions

The changing the values in this workbook does not have an effect on the published domain descriptions. Instead, the
descriptions have been copied into OSDU reference data `reference-data--OsduDomain`, which are delivered as manifests.

* [OsduDomain Value Documentation](../../E-R/reference-data/OsduDomain.1.0.0.md#reference-values-for-osdudomain100)
* [OsduDomain Manifest](../../ReferenceValues/Manifests/reference-data/FIXED/OsduDomain.1.0.0.json)

## Extending Domain Descriptions

Should it be required to augment or change the domain descriptions, apply the following changes:

1. Open the [OsduDomain.1.0.0.xlsx](../../ReferenceValues/Published/OsduDomain.1.0.0.xlsx) workbook.
2. Make the necessary/desired changes in the reference value definitions, save the workbook.
3. Then
    1. Optionally: run a test generation of
       the [manifest](../../ReferenceValues/Manifests/reference-data/FIXED/OsduDomain.1.0.0.json) by
       running `python OsduSchemaComposer.py -app`. Fix any spelling mistakes if necessary.
    2. Mandatory: Commit the changes in [OsduDomain.1.0.0.xlsx](../../ReferenceValues/Published/OsduDomain.1.0.0.xlsx)
       in git and run `python OsduSchemaComposer.py -app`.
    3. Commit the updated [manifest](../../ReferenceValues/Manifests/reference-data/FIXED/OsduDomain.1.0.0.json)
       and [README.md](../../ReferenceValues/Manifests/README.md) and any other files, which may have been changed.
    4. Push the committed changes to the remote repo on the OSDU git server.

# Entity - Domain Assignments

OSDU entities are associated to 
1. a single primary (contributor) domain
2. and zero or more consuming domains.

The domain assignment is easiest managed in the
workbook [Domains-and-datatypes-Registry.xlsx](Domains-and-datatypes-Registry.xlsx). This workbook is, however,
**_not_** the ultimate source for parsing, but the CSV document
[Domains-and-datatypes-Registry.csv](Domains-and-datatypes-Registry.csv). This text file is efficiently merged by git
and thus the authoritative source.

## Extending the Domain Assignments

Each time new entities are added to the OSDU schema repository new master-data and/or work-product-components must be
added to the list. The same procedure should be executed for selected other entities, e.g. catalog or content schemas.

Typically, reference-data group-type entities are not assigned to specific domains. Some fundamental lists are however
highlighted and added to the [Generic.Catalogs](../../E-R/_SubDomains/Domain-Generic.Catalogs.md) domain. The selection
of these highlighted entities is defined in
the [reference-data--Catalogs-Selection.json](reference-data--Catalogs-Selection.json). If any changes are required,
this file has to be updated before running the update sequence.

Also note that the script is only **_extending_** the entity domain association list. Deletions, e.g., is an entity is
deprecated, need to be carried out manually with great care.

### Step 1: Launch `python OsduSchemaComposer.py -app`

Keep the app open for the following steps.

### Step 2: Function menu "Domain Update: augment Entity - Domain Association CSV and update Domain pages"

This step updates the scratch file `_doc/_Domain/Domains-and-datatypes-Registry.csv.csv`, which is **not** committed (it is included in `.gitignore`). 

Now compare the scratch file with the official CSV:
* `_doc/_Domain/Domains-and-datatypes-Registry.csv.csv`
* `_doc/_Domain/Domains-and-datatypes-Registry.csv`

This is easily done, e.g., in PyCharm by selecting both files and selecting `<ctrl>D`. Alternatively, use a tool like
[WinMerge](https://winmerge.org/downloads/?lang=en). If there are new rows in the scratch file, insert them in
the `_doc/_Domain/Domains-and-datatypes-Registry.csv`.

### Step 3: Open the updated CSV in Excel

Open `_doc/_Domain/Domains-and-datatypes-Registry.csv` in Excel

1. Select all populated columns and rows
2. Copy the selected area of the spreadsheet into the copy/paste buffer (`<ctrl>C`).

### Step 4: Open Domains-and-datatypes-Registry.xlsx in Excel

1. Select the **Entity-to-Domain** sheet.
2. Move to cell A1 (top left corner of the spreadsheet)
3. **Paste by Value (V)** - this is important as a "paste all") will destroy the formatting.
4. Close the CSV file in Excel

The Excel workbook should look like this:

![Domains-and-datatypes-Registry.xlsx.png](Illustrations/Domains-and-datatypes-Registry.xlsx.png)

### Step 5: Edit the Excel Workbook

Now fill in the domain assignments.
1. For convenience, filter the Status column by removing all `Ok` values.
2. Look at Status cells with `Err` - the error should be explained in the cell to the right.
3. Look at Status cells with `--` these are new entities, which have not yet assigned. Place a `P` in the cell for the
   primary, governing data domain and a `C` for consuming domains.
4. Save the `Domains-and-datatypes-Registry.xlsx`

### Step 6: Overwrite Domains-and-datatypes-Registry.csv by _Save as_

Now update the Domains-and-datatypes-Registry.csv by
1. In Excel Domains-and-datatypes-Registry.xlsx, select `Save as`
2. Option **Save as type: "CSV (Comma delimited) (*.csv)"**
3. Default file name Domains-and-datatypes-Registry.csv - keep it
4. This file already exists - answer "Do you want to replace it?" with Yes.
5. CSV doesn't support multiple sheets - answer Yes to the question "To save only the active sheet, click OK"
6. Do **not** save the Domains-and-datatypes-Registry.xlsx again, this was already done in Step 5.4.
7. Compare with the earlier scratch file Domains-and-datatypes-Registry.csv.csv
   1. If there are differences, **re-run Step 2-6 again**.

### Step 7: Update Documentation

Assuming there were actual changes in the Domains-and-datatypes-Registry.csv:
1. In the OsduSchemaComposer, unselect all checkboxes.
2. Check the option in front of Documentation and, to speed up, Skip E-R diagram generation.
3. Click "Run Schema Generation" - this will update the mark-down documentation with the hyperlinks.
4. Commit the changes to git and push them to the remote git repo.

[Back to TOC](#TOC)