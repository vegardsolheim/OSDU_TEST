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

## PPDM Staging Area

When executing the Reference Value Manifest generation, the PPDM workbook containing the original PPDM reference value
list URLs is placed in the folder `ReferenceValues/Resources/PPDM/ReferenceValueListURLs`. 

* If this folder is absent or empty, the PPDM content is not synchronized. 
* There should only be one workbook with `.xlsx` or `.xlsm` extension in this folder.

