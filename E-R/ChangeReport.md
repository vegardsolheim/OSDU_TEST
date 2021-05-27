[[_TOC_]]

**Note:** Details as reported for each snapshot. The headlines and links to the 
auto-generated change reports are auto-appended when the community
schema mirror site changes (new snapshot). The community mirror site is located at 
https://community.opengroup.org/osdu/data/data-definitions/-/tree/master.
Additional comments can be added after the link to the auto-generated 
change report.

# Snapshot 2021-04-01 
Detailed report [2021-04-01](./_ChangeReports/ChangeReport-2021-04-01.md).
1. Addressing schema change requests implied by 
   [ADR #16 Array of Objects support by Indexer](https://community.opengroup.org/osdu/platform/system/indexer-service/-/issues/16)
1. Removed reference value records with duplicate ids.
   1. Update LogCurveType such that all PWLS values become available. 
      The unique id was constructed by combining CompanyName:CurveMnemonic leaving 
      392 records out because they were dropped. Now duplicate records with the same
      CompanyName:CurveMnemonic are suffixed by a counter, e.g. CompanyName:CurveMnemonic:3
      for the third occurrence of this CompanyName:CurveMnemonic in the incoming
      raw "PWLS v3.0 Logs.xlsx" Curves sheet


# Snapshot 2021-04-29
Detailed report [2021-04-29](./_ChangeReports/ChangeReport-2021-04-29.md).
1. Added `osdu:wks:work-product-component--WellLog:1.1.0`, which enables WellLogs to support
   sampling other than measured depth.
1. Added `osdu:wks:reference-data--WellLogSamplingDomainType:1.0.0`, classifying the 
   WellLog sampling type.
1. Correcting the `osdu:wks:work-product-component--TubularUmbilical:1.0.0` review status to 
   Accepted.