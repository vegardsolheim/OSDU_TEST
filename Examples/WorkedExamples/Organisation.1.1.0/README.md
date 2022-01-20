**DRAFT to be completed...**

This document describes and provides examples for the different data elements
of [`osdu:wks:master-data--Organisation:1.1.0`](../../../E-R/master-data/Organisation.1.0.0.md) and the relationship
to [`osdu:wks:master-data--GeoPoliticalEntity:1.0.0`](../../../E-R/master-data/GeoPoliticalEntity.1.0.0.md).

The important update in master-data--Organisation:1.1.0 is the introduction of parent-child relationship attribute to be
able to support (which business case?).

The entity relationships are shown in the diagram below:

![Model](Illustrations/OrganisationParentChild.png)

Company A has a number of organisations (`LOBId` in LineOfBusiness table), which operate in
different regions (`RegionId` in Regions table). Within each organisation, there are so-called SubUnits (`LOBId` in
SubUnits table).

...



