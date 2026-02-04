<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# AbstractRemark [Status: Accepted]
A remark object, pairing a remark text with a source, e.g. an author, and a date, which is typically included in an array. The RemarkSequenceNumber acts as unique key in this case.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractRemark:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M20, tag v0.23.0
* Link to &rarr; Proposal workbook [AbstractRemark.1.0.0.xlsx](../../Proposals/abstract/AbstractRemark.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractRemark.1.0.0.json](../../Authoring/abstract/AbstractRemark.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractRemark.1.0.0.json](../../Generated/abstract/AbstractRemark.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractRemark.1.0.0.json](https://community.opengroup.org/osdu/data/data-definitions/-/tree/master/SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractRemark.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams AbstractRemark


## Outgoing Relationships for AbstractRemark

![AbstractRemark](../_diagrams/abstract/AbstractRemark.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## AbstractRemark Referenced by other Entities

![AbstractRemark](../_diagrams/abstract/AbstractRemark.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractRemark Properties

## Table of AbstractRemark Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|RemarkSequenceNumber| |integer|optional|Remark Sequence Number|A unique identifier for each remark record. This identifier is used to uniquely identify a member in an array of remarks.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|1|
|Remark| |string|optional|Remark|A descriptive comment for this remark.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RemarkSource| |string|optional|Remark Source|The person, vendor, interpreter or other provider of information.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|RemarkDate| |string|optional|Remark Date|The date the remark was issued.|(No pattern)|date|DateTime|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractRemark.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [AbstractDecisionQualityElement.1.0.0](AbstractDecisionQualityElement.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [AbstractGenericReservoirUnit.2.0.0](AbstractGenericReservoirUnit.2.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [AbstractTrigger.1.0.0](AbstractTrigger.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [BiostratigraphicStudy.1.0.0](../work-product-component/BiostratigraphicStudy.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [BusinessDecision.1.0.0](../master-data/BusinessDecision.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [CasingComponentCatalog.1.0.0](../reference-data/CasingComponentCatalog.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [CatalogMaterialGrade.1.0.0](../reference-data/CatalogMaterialGrade.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [FluidModel.1.0.0](../work-product-component/FluidModel.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [GenericSite.1.0.0](../master-data/GenericSite.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [GenericSite.1.1.0](../master-data/GenericSite.1.1.0.md) | Remarks[] | many (as array) |  |
| Included by | [GenericSite.1.1.1](../master-data/GenericSite.1.1.1.md) | Remarks[] | many (as array) |  |
| Included by | [GravityMagneticAcquisitionSurvey.1.0.0](../master-data/GravityMagneticAcquisitionSurvey.1.0.0.md) | EquipmentDetails[].Remarks[] | many (as array) |  |
| Included by | [GravityMagneticAcquisitionSurvey.1.0.0](../master-data/GravityMagneticAcquisitionSurvey.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [Reservoir.1.2.0](../master-data/Reservoir.1.2.0.md) | Remarks[] | many (as array) |  |
| Included by | [ReservoirSimulationRockPhysicsModel.1.0.0](../work-product-component/ReservoirSimulationRockPhysicsModel.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.CorrectionRemarks | one |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | SampleAcquisition.Remarks[] | many (as array) |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | RecombinationSpecification.Remarks[] | many (as array) |  |
| Included by | [Sample.2.0.0](../master-data/Sample.2.0.0.md) | SamplePreparation[].Remarks[] | many (as array) |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | SampleAcquisition.SampleAcquisitionDetail.CorrectionRemarks | one |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | SampleAcquisition.Remarks[] | many (as array) |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | Remarks[] | many (as array) |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | RecombinationSpecification.Remarks[] | many (as array) |  |
| Included by | [Sample.2.1.0](../master-data/Sample.2.1.0.md) | SamplePreparation[].Remarks[] | many (as array) |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | SampleAcquisition.SampleAcquisitionDetail.CorrectionRemarks | one |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | SampleAcquisition.Remarks[] | many (as array) |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | RecombinationSpecification.Remarks[] | many (as array) |  |
| Included by | [Sample.3.0.0](../master-data/Sample.3.0.0.md) | SamplePreparation[].Remarks[] | many (as array) |  |
| Included by | [SampleChainOfCustodyEvent.1.0.0](../master-data/SampleChainOfCustodyEvent.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [SampleChainOfCustodyEvent.1.1.0](../master-data/SampleChainOfCustodyEvent.1.1.0.md) | Remarks[] | many (as array) |  |
| Included by | [SampleContainer.1.0.0](../master-data/SampleContainer.1.0.0.md) | Remarks | one |  |
| Included by | [SampleImage.1.1.0](../work-product-component/SampleImage.1.1.0.md) | Remarks[] | many (as array) |  |
| Included by | [SamplesAnalysesReport.1.0.0](../work-product-component/SamplesAnalysesReport.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [SamplesAnalysis.1.0.0](../work-product-component/SamplesAnalysis.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [SamplesAnalysis.2.0.0](../work-product-component/SamplesAnalysis.2.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [SaturationFunctionSet.1.0.0](../work-product-component/SaturationFunctionSet.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [SeismicFault.2.0.0](../work-product-component/SeismicFault.2.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [SeismicHorizon.2.0.0](../work-product-component/SeismicHorizon.2.0.0.md) | Remark[] | many (as array) |  |
| Included by | [SeismicHorizon.2.1.0](../work-product-component/SeismicHorizon.2.1.0.md) | Remark[] | many (as array) |  |
| Included by | [WellboreHoldUpDepth.1.0.0](../master-data/WellboreHoldUpDepth.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [WellLicense.1.0.0](../master-data/WellLicense.1.0.0.md) | LicenseRemarks[] | many (as array) |  |
| Included by | [WellLog.1.5.0](../work-product-component/WellLog.1.5.0.md) | Remarks[] | many (as array) |  |
| Included by | [WellLogAcquisition.1.0.0](../master-data/WellLogAcquisition.1.0.0.md) | LogRuns[].Remarks[] | many (as array) |  |
| Included by | [WellLogAcquisition.1.0.0](../master-data/WellLogAcquisition.1.0.0.md) | LogRuns[].LogPasses[].Remarks[] | many (as array) |  |
| Included by | [WellMAASP.1.0.0](../work-product-component/WellMAASP.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [WellPressureTestInterpretation.1.0.0](../work-product-component/WellPressureTestInterpretation.1.0.0.md) | Remarks[] | many (as array) |  |
| Included by | [WellPressureTestInterpretation.1.0.0](../work-product-component/WellPressureTestInterpretation.1.0.0.md) | InterpretationResults[].InterpretationInput.Remarks[] | many (as array) |  |
| Included by | [WellPressureTestInterpretation.1.0.0](../work-product-component/WellPressureTestInterpretation.1.0.0.md) | InterpretationResults[].Remarks[] | many (as array) |  |
| Included by | [WellSiteStructure.1.0.0](../master-data/WellSiteStructure.1.0.0.md) | Remarks[] | many (as array) |  |

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# About the Report

The report presents the un-wrapped schema, i.e. any schema fragment inclusions are chased and included. The nested structure of the schema is represented by a "." notation. Example:
```
{
  "PropertyBlock": {
    "NestedProperty": "Value"
  }
}
```
This results into the "Cumulative Name" `PropertyBlock.NestedProperty`.
The documentation of the `PropertyBlock` object will appear in _italic_.

DEPRECATED properties or sub-structures are marked with ~~strike through text~~.

Arrays are indicated in "Cumulative Name" by `[]`.

In some places the schema uses the `oneOf` JSON schema keyword. The array members represent schema options or alternatives. Only one option is realized in a specific record. For the documentation the alternatives are listed in the "Parent Type" column with the `oneOf[n]` label; "n" represents the running number of the option in the `oneOf` array.


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)

# Copyright Notice
_**Copyright 2023, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._