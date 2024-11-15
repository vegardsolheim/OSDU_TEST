<a name="TOC"></a>

### Table of Contents

[[_TOC_]]

# Proppant Agent [Status: Accepted]
Defines the properties of a Proppant and it's test values.
* Source `kind` (`x-osdu-schema-source`): `osdu:wks:AbstractProppantAgent:1.0.0`
* Schema status: PUBLISHED
* First deployed with milestone M23.1, tag v0.26.1
* Link to &rarr; Proposal workbook [AbstractProppantAgent.1.0.0.xlsx](https://gitlab.opengroup.org/osdu/subcommittees/data-def/work-products/schema/-/tree/master/Proposals/abstract/AbstractProppantAgent.1.0.0.xlsx) — (the link refers to a resource in the OSDU Member GitLab)
* Link to &rarr; [Authoring Schema AbstractProppantAgent.1.0.0.json](../../Authoring/abstract/AbstractProppantAgent.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractProppantAgent.1.0.0.json](../../Generated/abstract/AbstractProppantAgent.1.0.0.json)
* Link to &rarr; [Community Schema Registration Resource AbstractProppantAgent.1.0.0.json](../../SchemaRegistrationResources/shared-schemas/osdu/abstract/AbstractProppantAgent.1.0.0.json)

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# E-R Diagrams Proppant Agent


## Outgoing Relationships for Proppant Agent

![Proppant Agent](../_diagrams/abstract/AbstractProppantAgent.1.0.0.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Proppant Agent Referenced by other Entities

![Proppant Agent](../_diagrams/abstract/AbstractProppantAgent.1.0.0.ref.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


## Legend

![Legend](../_diagrams/Legend.png)


[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# Proppant Agent Properties

## Table of Proppant Agent Properties (Version 1.0.0)

|Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Frame of Reference|Indexing hint|Derived|Natural key|Example|
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
|ProppantName| |string|optional|Proppant Name|The name of the proppant.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|70 Ottawa Sand|
|FrictionCoefficientLaminar| |number|optional|Friction Coefficient Laminar|Laminar flow friction coefficient.|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|FrictionCoefficientTurbulent| |number|optional|Friction Coefficient Turbulent|Turbulent flow friction coefficient.|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|MassAbsorptionCoefficient| |number|optional|Mass Absorption Coefficient|Characterizes how easily radiation passes through a material. This can be used to compute the concentration of proppant in a slurry using a densitometer.|(No pattern)|(No format)|UOM:area per mass|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|MeshSizeHigh| |integer|optional|Mesh Size High|Integer high value of sieve mesh size: for 4070 sand, this value is 70. For a 70 sand this would be 70.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|70|
|MeshSizeLow| |integer|optional|Mesh Size Low|Integer low value of sieve mesh size: for 4070 sand, this value is 40.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|70|
|ProppantTypeID<br> &rarr; [StimProppantAgentType](../reference-data/StimProppantAgentType.1.0.0.md)| |string|optional|Proppant Type ID|Proppant type or function.|<code>^[\w\-\.]+:reference-data\-\-StimProppantAgentType:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [StimProppantAgentType](../reference-data/StimProppantAgentType.1.0.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|namespace:reference-data--StimProppantAgentType:Sand:|
|UnconfinedCompressiveStrength| |number|optional|Unconfined Compressive Strength|The unconfined compressive strength of the proppant.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_ISO13503_2Properties[]_| |_object_|_optional_|_Stim ISO13503_2 Properties_|_ISO13503_2 properties for this proppant agent._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ISO13503_2Properties[].AbsoluteDensity| |number|optional|Absolute Density|The density the material would have if no intra-granular porosity is present. (e.g. Boyle's Law porosimetry).|(No pattern)|(No format)|UOM:mass per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].AcidSolubility| |number|optional|Acid Solubility|The solubility of a proppant in 12:3 HCl:HF for 30 minutes at 150°F is an indication of the amount of soluble materials (i.e. carbonates, feldspars, iron oxides, clays, etc) present in the proppant.|(No pattern)|(No format)|UOM:mass per mass|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].ApparentDensity| |number|optional|Apparent Density|Apparent density excludes extra-granular porosity by placing a known mass in a volume of fluid and determining how much of the fluid is displaced (Archimedes).|(No pattern)|(No format)|UOM:mass per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].BulkDensity| |number|optional|Bulk Density|Bulk density includes both the proppant and the porosity. This is measured by filling a known volume with dry proppant and measuring the weight.|(No pattern)|(No format)|UOM:mass per volume|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].ClustersPercent| |number|optional|Clusters Percent|Percentage of undesirable agglomerated discrete proppant particles which typically occurs more with inefficiently processed natural sand proppants as opposed to manufactured ceramic proppants. ISO 13503-2 and API RP19C limit the mass of clusters to less than 1%.|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_ISO13503_2Properties[].CrushTestData[]_| |_object_|_optional_|_ISO13503_2 Crush Test Data_|_Crush Test Data Fragment Description: ISO13503_2 crush test data for this instance of ISO13503_2 data for the proppant agent._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ISO13503_2Properties[].CrushTestData[].Fines| |number|optional|Fines|Mass percentage of fines after being exposed to stress.|(No pattern)|(No format)|UOM:mass per mass|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].CrushTestData[].Stress| |number|optional|Stress|Stress measured at a point during a crush test.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].KValue| |integer|optional|K Value|Crush test classification indicating the highest stress level at which a proppant generated no more than 10% crushed material rounded down to the nearest 1,000 psi during a crush test. For example, a value of 14 means 14k which is 14000 psi.|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].LossOnIgnition| |number|optional|Loss On Ignition|A mass loss (gravimetric) test method applied to coated proppants only, which determines the mass of resin coating applied to a natural sand or manufactured proppant by means of thorough combustion of the flammable resin from the nonflammable proppant. Reported as a % of original mass.|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].MeanParticleDiameter| |number|optional|Mean Particle Diameter|The mean diameter of particles in a sample of proppant.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].MedianParticleDiameter| |number|optional|Median Particle Diameter|The median diameter of particles in a sample of proppant.|(No pattern)|(No format)|UOM:length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].Roundness| |number|optional|Roundness|Krumbein Roundness Shape Factor that is a measure of the relative sharpness of grain corners or of grain curvature. Krumbein and Sloss (1963) are the most widely used method of determining shape factors.|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_ISO13503_2Properties[].SieveAnalysisData[]_| |_object_|_optional_|_ISO13503_2 Sieve Analysis Data_|_Sieve Analysis Data Fragment Description: ISO13503_2 sieve analysis data for this instance of ISO13503_2 data for the proppant agent._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ISO13503_2Properties[].SieveAnalysisData[].PercentRetained| |number|optional|Percent Retained|The percentage of mass retained in the sieve.|(No pattern)|(No format)|UOM:mass per mass|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].SieveAnalysisData[].SieveNumber| |integer|optional|Sieve Number|ASTM US Standard Mesh opening size used in the sieve analysis test. To indicate Pan, use 0.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].SpecificGravity| |number|optional|Specific Gravity|Not formally part of ISO 13503.2 properties, the specific gravity is the apparent density of the proppant divided by the density of water.|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].Sphericity| |number|optional|Sphericity|Krumbein Sphericity Shape Factor that is a measure of how closely a proppant particle approaches the shape of a sphere. Krumbein and Sloss (1963) are the most widely used method of determining shape factors.|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].TurbidityNTU| |number|optional|Turbidity NTU|A measure of water clarity, how much the material suspended in water decreases the passage of light through the water.   Measured according to USEPA 180.1 and expressed in Nephelometric Turbidity Units (NTU).|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_2Properties[].TurbidityFNU| |number|optional|Turbidity FNU|A measure of water clarity, how much the material suspended in water decreases the passage of light through the water. Measured according to ISO 7027 and expressed in Formazin Nephelometric Units (FNU).|(No pattern)|(No format)|UOM:dimensionless|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|_ISO13503_5Point[]_| |_object_|_optional_|_ISO13503_5 properties for this proppant agent._|_ISO13503_5 point properties for this proppant agent._|_(No pattern)_|_(No format)_|_(No frame of reference)_|_object (default)_|_(Not derived)_|_(No natural key)_|_(No example)_|
|ISO13503_5Point[].Conductivity| |number|optional|Conductivity|Proppant conductivity under stress.|(No pattern)|(No format)|UOM:permeability length|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_5Point[].Permeability| |number|optional|Permeability|Proppant permeability under stress.|(No pattern)|(No format)|UOM:permeability rock|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_5Point[].StressApplied| |number|optional|Stress Applied|The amount of stress applied.|(No pattern)|(No format)|UOM:pressure|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|ISO13503_5Point[].Temperature| |number|optional|Temperature|The temperature at the time measurements were taken.|(No pattern)|(No format)|UOM:thermodynamic temperature|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SupplierName| |string|optional|Supplier Name|The name of the proppant supplier.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|ASTM Sands|
|SupplierID<br> &rarr; [Organisation](../master-data/Organisation.1.2.0.md)| |string|optional|Supplier ID|Identifier of service company organisation providing this proppant agent for the stimulation job.|<code>^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$</code> &rarr; [Organisation](../master-data/Organisation.1.2.0.md)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|
|SupplierProductCode| |string|optional|Supplier Product Code|Supplier's product number/code.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|70OTTSAND|
|Remarks| |string|optional|Remarks|General remarks about this proppant agent.|(No pattern)|(No format)|(No frame of reference)|(No indexing hint)|(Not derived)|(No natural key)|(No example)|

[Back to Overview README](../README.md) --- [Back to TOC](#TOC)


# AbstractProppantAgent.1.0.0 Usage

|Usage Kind|Target Entity|Target Property|Cardinality|Note|
|-----|-----|-----|-----|-----|
| Included by | [StimulationJob.1.0.0](../work-product-component/StimulationJob.1.0.0.md) | MaterialCatalog[].ProppantAgents[] | many (as array) |  |
| Included by | [StimulationJob.1.1.0](../work-product-component/StimulationJob.1.1.0.md) | MaterialCatalog[].ProppantAgents[] | many (as array) |  |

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
_**Copyright 2024, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._