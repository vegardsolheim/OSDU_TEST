[[_TOC_]]

# Migration to `osdu:wks:master-data--OperationsReport:1.1.0`

For owners and consumers of Operations Report data, please find below the migration instructions based on changes
from [OperationsReport.1.0.0](../../../E-R/master-data/OperationsReport.1.0.0.md) 
to [OperationsReport.1.1.0](../../../E-R/master-data/OperationsReport.1.1.0.md)

## Deprecated Properties

|Property|Value Type|Migration Instructions|
|--------|----------|----------------------|
~~data.Customer~~|~~string~~|Use WellActivity.1.0.0. It has a property to WellActivityCustomer.1.0.0 for Customer.|
~~data.StewardingCompany~~|~~string~~|Use WellActivity.1.0.0.  It has a property to WellActivityStewardingOrg.1.0.0 for Stewarding Company.| 
~~data.StewardingCompanyTeam~~|~~string~~|Use WellActivity.1.0.0.  It has a property to WellActivityStewardingOrg.1.0.0 for Stewarding Company Team.|
~~data.CustomerId~~|~~string~~|Use WellActivity.1.0.0. It has a property to WellActivityCustomer.1.0.0 for Customer ID.|
~~data.StewardingCompanyID~~|~~string~~|Use WellActivity.1.0.0.  It has a property to WellActivityStewardingOrg.1.0.0 for Stewarding Company ID.|
~~data.StewardingCompanyTeamID~~|~~string~~|Use WellActivity.1.0.0.  It has a property to WellActivityStewardingOrg.1.0.0 for Stewarding Company Team ID.|
~~Drill Activity nested object Duration property~~|~~string~~|In OperationsReport.1.1.0 it is numeric with UOM:Time.|
~~Drill Activity~~|~~string~~|In OperationsReport.1.1.0 use Operations Activity.|
~~DrillReportStatusInfo~~|~~string~~|In OperationsReport.1.1.0 use Operations Report Status Info.|
~~Forecast24Hr~~|~~string~~|In OperationsReport.1.1.0 use Operations Report Status Info.Forecast24Hr.|
~~Duration~~|~~string~~|In OperationsReport.1.1.0 use Operations Activity.ActualDuraction.|

## Record Migration

Nothing to be done because the information to create WellActivity record is incomplete.

|Property|Value Type|Migration Instructions|
|--------|----------|----------------------|
|DrillingActivityStatusReport.Status Info|array|In OperationsReport.1.1.0 use Operations Report Status Info.|

## Application Update

Applications should embrace WellActivity and populate the designated data.Customer, data.StewardingCompany,
data.StewardingCompanyTeam in the Well Activity records, and make OperationsReport refer to WellActivity.

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)