<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:master-data--ConnectedSourceRegistryEntry:1.1.0`

A data migration needs to consider populating the resources for "_List of SMTP Server schemes available for use in mailing the detailed eds's report_" in [`osdu:wks:master-data--ConnectedSourceRegistryEntry:1.1.0`](../../../E-R/master-data/ConnectedSourceRegistryEntry.1.1.0.md):

| Cumulative Name                        | Value Type         | Description                                                                                                                                         | Migration Instructions                                                                   |
|----------------------------------------|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| _data.SmtpSchemes[]_                   | _array of objects_ | _List of SMTP Server schemes available for use in mailing the detailed eds's report. Fragment Description: Metadata used to mail the EDS's Report._ |                                                                                          |
| data.SmtpSchemes[].Name                | string             | Unique name given to a smtp scheme                                                                                                                  | **Mandatory:** must be populated if a `SmtpSchemes` is created with one or more members. |
| data.SmtpSchemes[].SmtpUserKeyName     | string             | Key for the SMTP User.                                                                                                                              | Optional new property.                                                                   |
| data.SmtpSchemes[].SmtpPasswordKeyName | string             | Key for the SMTP Password.                                                                                                                          | Optional new property.                                                                   |
| data.SmtpSchemes[].SmtpSenderMail      | string             | Sender's Mail address                                                                                                                               | Optional new property.                                                                   |
| data.SmtpSchemes[].SmtpTimeOut         | integer            | Timeout Time For The SMTP Server .                                                                                                                  | Optional new property.                                                                   |
| data.SmtpSchemes[].SmtpRetryLimit      | integer            | limit to retry for the connection.                                                                                                                  | Optional new property.                                                                   |
| data.SmtpSchemes[].SmtpHostKeyName     | string             | Key for the SMTP Host.                                                                                                                              | Optional new property.                                                                   |
| data.SmtpSchemes[].SmtpStartTLS        | boolean            | Type of Protocol for Connection.                                                                                                                    | Optional new property.                                                                   |
| data.SmtpSchemes[].SmtpSSL             | boolean            | Type of Protocol for Connection.                                                                                                                    | Optional new property.                                                                   |
| data.SmtpSchemes[].SmtpPort            | integer            | SMTP Port for the connection,its different for SSL/StartTLS                                                                                         | Optional new property.                                                                   |
| data.SmtpSchemes[].SmtpReceiverMail[]  | string             | list of Receiver's Mail address                                                                                                                     | Optional new property.                                                                   |
| data.SmtpSchemes[].ReportStartDate     | string             | start date from which report is required                                                                                                            | Optional new property.                                                                   |
| data.SmtpSchemes[].ReportEndDate       | string             | end date till report is required                                                                                                                    | Optional new property.                                                                   |
| data.AirflowStableAPIUrl               | string             | Connectivity information for Airflow endpoints to get more information of Manifest Ingestion.                                                       | Optional new property.                                                                   |

[Back to TOC](#TOC)

---

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
