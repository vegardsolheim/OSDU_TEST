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
1. Added [`osdu:wks:work-product-component--WellLog:1.1.0`](../E-R/work-product-component/WellLog.1.1.0.md), 
   which enables WellLogs to support sampling other than measured depth.
1. Added [`osdu:wks:reference-data--WellLogSamplingDomainType:1.0.0`](../E-R/reference-data/WellLogSamplingDomainType.1.0.0.md), 
   classifying the WellLog sampling type.
1. Correcting the 
   [`osdu:wks:work-product-component--TubularUmbilical:1.0.0`](../E-R/work-product-component/TubularUmbilical.1.0.0.md) 
   review status to Accepted.
1. Added [`osdu:wks:reference-data--PropertyType:1.0.0`](../E-R/reference-data/PropertyType.1.0.0.md) 
   representing the OPEN Energistics PWLS 3 property types. These reference data records are 
   identified by UUIDs. To increase usability
   via search, [`osdu:wks:AbstractPropertyType:1.0.0`](../E-R/abstract/AbstractPropertyType.1.0.0.md) 
   was added, which combines the `id` with the derived `Name` of the referenced record.
1. **Activity Model** <br>
   Major data model contribution informed by Energistics and extended to support workflows.
   The capabilities are best understood via the [WorkedExamples](../Examples/WorkedExamples/Activity/README.md).
   The main schemas are:
   1. [`osdu:wks:work-product-component--Activity:1.0.0`](../E-R/work-product-component/Activity.1.0.0.md) for 
      normal software processing activities,
   1. [`osdu:wks:master-data--ActivityTemplate:1.0.0`](../E-R/master-data/ActivityTemplate.1.0.0.md) for workflows, and
   1. [`osdu:wks:master-data--ActivityTemplateArc:1.0.0`](../E-R/master-data/ActivityTemplateArc.1.0.0.md) to control
      the sequence of activity templates.
1. **Helicopter Resources Coordination** <br>
   This operator led initiative created the following new types:
   1. [`osdu:wks:master-data--Heliport:1.0.0`](./master-data/Heliport.1.0.0.md) 
      _A designated landing and take-off place for helicopters._
   1. [`osdu:wks:work-product-component--HelicopterResourceSchedule:1.0.0`](./work-product-component/HelicopterResourceSchedule.1.0.0.md)
      _Specification of a schedule that contains all that is required as a basis for execution, and that specifies start and end dates for component activities_
   1. [`osdu:wks:work-product-component--ResourceScheduleActivity:1.0.0`](./work-product-component/ResourceScheduleActivity.1.0.0.md)|   
      _According to ISO "Individual that is something happening or changing"_