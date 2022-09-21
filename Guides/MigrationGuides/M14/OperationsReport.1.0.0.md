[[_TOC_]]

# Migration to `osdu:wks:master-data--OperationsReport:1.1.0`

For owners and consumers of Operations Report data, please find below the migration instructions based on changes
from [OperationsReport.1.0.0](../../../E-R/master-data/OperationsReport.1.0.0.md) 
to [OperationsReport.1.1.0](../../../E-R/master-data/OperationsReport.1.1.0.md)

Operations Report v.1.0.0 initially covered only Drilling Report.  In v.1.1.0, it is expanded to include more Operations Report details.  We will continue to do enhancements as needed.

## Deprecated Properties

|Deprecated|Superseded |Superseded Name| Description
|--------|----------|----------------------|--------|
partition-id:master-data--OperationsReport:1.0.0:Customer|partition-id:master-data--WellActivity:1.0.0:Customer|Customer|DEPRECATED: Customer property was moved to WellActivity.1.0.0. Migrate and use WellActivity:1.0.0:Customer for this property.|
partition-id:master-data--OperationsReport:1.0.0:StewardingCompany|partition-id:master-data--WellActivity:1.0.0:StewardingCompany|Stewarding Company|DEPRECATED: Stewarding Company moved to WellActivity.1.0.0. Migrate and use WellActivity:1.0.0:StewardingCompany for this property.| 
partition-id:master-data--OperationsReport:1.0.0:StewardingCompanyTeam|partition-id:master-data--WellActivity:1.0.0:StewardingCompanyTeam|Stewarding Company Team|DEPRECATED: Stewarding Company Team moved to WellActivity.1.0.0. Migrate and use WellActivity:1.0.0:StewardingCompanyTeam for this property.  | 
partition-id:master-data--OperationsReport:1.0.0:CustomerId|partition-id:master-data--WellActivity:1.0.0:CustomerId|Customer ID|DEPRECATED: CustomerId moved to WellActivity.1.0.0. Migrate and use WellActivity:1.0.0:CustomerId for this property. | 
partition-id:master-data--OperationsReport:1.0.0:StewardingCompanyID|partition-id:master-data--WellActivity:1.0.0:StewardingCompanyID|Stewarding Company ID|DEPRECATED: StewardingCompanyID moved to WellActivity.1.0.0. Migrate and use WellActivity:1.0.0:StewardingCompanyID for this property. | 
partition-id:master-data--OperationsReport:1.0.0:StewardingCompanyTeamID|partition-id:master-data--WellActivity:1.0.0:StewardingCompanyTeamID|Stewarding Company Team ID|DEPRECATED: StewardingCompanyTeamID moved to WellActivity.1.0.0. Migrate and use WellActivity:1.0.0:StewardingCompanyTeamID for this property.  | 
partition-id:master-data--OperationsReport:1.0.0:DrillActivity|partition-id:master-data--OperationsReport:1.1.0:OperationsActivity|Operations Activity|DEPRECATED: DrillActivity nested object was renamed OperationsActivity in OperationsReport.1.1.0. Migrate and use OperationsReport:1.1.0:OperationsActivity for this property.  | 
partition-id:master-data--OperationsReport:1.0.0:DrillActivity.Duration|partition-id:master-data--OperationsReport:1.1.0:OperationsActivity.ActualDuration|Actual Duration|DEPRECATED: Duration of type string was replaced with ActualDuration of type UOM:Time in OperationsReport.1.1.0. Migrate and use OperationsReport:1.1.0:OperationsActivity.ActualDuration for this property. | 
partition-id:master-data--OperationsReport:1.0.0:DrillingReportStatusInfo|partition-id:master-data--OperationsReport:1.1.0:OperationsReportStatusInfo|Operations Report Status Info|DEPRECATED: DrillingReportStatusInfo nested object was renamed OperationsReportStatusInfo in OperationsReport.1.1.0. Migrate and use OperationsReport:1.1.0:OperationsActivity.OperationsReportStatusInfo for this property. | 
partition-id:master-data--OperationsReport:1.0.0:Forecast24Hr|partition-id:master-data--OperationsReport:1.1.0:OperationsReportStatusInfo.Forecast24Hr|Forecast 24Hr|DEPRECATED: Forecast24Hr was consolidated with OperationsReportStatusInfo.Forecast24Hr in OperationsReport.1.1.0. Migrate and use OperationsReport:1.1.0:OperationsReportStatusInfo.Forecast24Hr for this property.  | 

## Application Update

Applications should migrate to Operations Report v.1.1.0 and Well Activity v.1.0.0 to take advantage of additional data being captured in the data model.  

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)
