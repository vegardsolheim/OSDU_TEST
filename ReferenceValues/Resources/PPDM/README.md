# PPDM-OSDU reference List Process

The workflow is explained in the following document:

[![img.png](PPDM_OSDU-Thumbnail.png)](./PPDM_OSDU%20Retrieval%20Process_2023-06-06%20Approved.pdf)

For communication purposes, please use the [Slack channel #wg-data-concepts-ppdm-integration](https://og.enterprise.slack.com/archives/C029F5KJKQQ)

# PPDM Content Update Procedure

When PPDM delivers new content, the content is not replicated in the OSDU GitLab. A workbook containing all PPDM
governed lists is shared via direct communication. This workbook contains, among other details, 
1. the OSDU reference-data type names (without semantic version number)
2. the reference-list download URL
3. the last update of the reference-list.

The workbook is typically delivered by PPDM staff as workbook, e.g., `referencelist_2023_11_09.xlsm`. OSDU places the
workbook in the [./ReferenceValues/Resources/PPDM/InventoryOfLists](./InventoryOfLists) folder **_renamed_**
as [ReferenceLists.xlsm](./InventoryOfLists/ReferenceLists.xlsm). The OsduSchemaComposer loads this file for processing.

The folder  [./ReferenceValues/Resources/PPDM/InventoryOfLists](./InventoryOfLists) should only contain one workbook as 
member. If there are multiple files, the one with the latest modification date is selected for processing.

## PPDM Staging Area

When executing the Reference Value Manifest generation, the PPDM workbook containing the original PPDM reference value
list URLs is placed in the folder `ReferenceValues/Resources/PPDM/ReferenceValueListURLs`. 

* If this folder is absent or empty, the PPDM content is not synchronized. 
* There should only be one workbook with `.xlsx` or `.xlsm` extension in this folder.

