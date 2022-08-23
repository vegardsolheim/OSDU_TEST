[[_TOC_]]

# Migration to `osdu:wks:master-data--OperationsReport:1.1.0`

For owners and consumers of Operations Report data, please find below the migration instructions based on changes
from [OperationsReports.1.0.0](../../../E-R/master-data/OperationsReport.1.0.0.md)
to [OperationsReport.1.1.0](../../../E-R/master-data/OperationsReport.1.1.0.md)

## Deprecated Properties

|Property|Value Type|Migration Instructions|
|--------|----------|----------------------|
|~~data.Customer~~|~~string~~|Use WellActivity.1.0.0 - need to elaborate|
~~data.StewardingCompany~~|~~string~~|Use WellActivity.1.0.0 - need to elaborate|
~~data.StewardingCompanyTeam~~|~~string~~|Use WellActivity.1.0.0 - need to elaborate|
~~data.CustomerId~~|~~string~~|Use WellActivity.1.0.0 - need to elaborate|
~~data.StewardingCompanyID~~|~~string~~|Use WellActivity.1.0.0 - need to elaborate|
~~data.StewardingCompanyTeamID~~|~~string~~|Use WellActivity.1.0.0 - need to elaborate|

## Record Migration

Nothing to be done because the information to create WellActivity record is incomplete.

## Application Update

Applications should embrace WellActivity and populate the designated data.Customer, data.StewardingCompany,
data.StewardingCompanyTeam in the Well Activity records, and make OperationsReport refer to WellActivity.

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)