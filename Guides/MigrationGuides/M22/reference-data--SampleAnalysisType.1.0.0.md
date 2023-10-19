<a name="TOC"></a>

[[_TOC_]]

# Migration to `osdu:wks:reference-data--SampleAnalysisType:1.0.0`

Changes between [osdu:wks:reference-data--SampleAnalysisType:1.0.0](../../../E-R/reference-data/SampleAnalysisType.1.0.0.md) and [osdu:wks:reference-data--SampleAnalysisType:1.0.0](../../../E-R/reference-data/SampleAnalysisType.1.0.0.md) are listed below.

The published M21 catalog was patched for the changes
1. FlowAssuranceProperties &rarr; FlowAssurance
2. Removal of blanks in the Code values causing `%20` to appear in the ids.

[//]: # "The Schema property change table contains manual comments, which must be protected? (Yes/No): No"
[//]: # "Please do not add any comments below this line. The following lines are auto-generated."

# Schema Changes

**_No Schema Changes._**

[//]: # "End of section Schema Changes"

# Reference Data Changes

| `id` | Name | Description | Change Notes |
| ----- | ----- | ----- | ----- |
| partition-id:reference-data--SampleAnalysisType:Basic%20Rock%20Properties | ~~Basic Rock Properties~~ | ~~Basic Rock Properties with no SubFamily can be used when a) there is no conceptually valid subfamily for a given data set, b) the valid subfamily cannot be determined (for example if legacy metadata has been lost) or c) if no effort has been made to determine and assign a relevant subfamily.~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:Basic%20Rock%20Properties.Crushed%20Rock%20Analysis | ~~Basic Rock Properties, Crushed Rock Analysis~~ | ~~Basic rock properties evaluated on an intact plug sample via a Crushed Rock Analysis technique that may or may not include porosity, air permeability, water/gas/oil saturations, grain density, bulk density, plug volumetrics and weights. Crushed rock method should be specified in the remarks: GRI, TruSat, etc~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:Basic%20Rock%20Properties.DigitalRockModelling | ~~Basic Rock Properties, Digital Rock Modelling~~ | ~~Starting with scans or photography (e.g. CT) of physical samples, various digital models can be created and run to measure different properties digitally. Measurements often include pore scale modelling. Other existing measured data can be used to calibrate such a digital rock model.~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:Basic%20Rock%20Properties.ProbePermeameter | ~~Basic Rock Properties, Probe Permeameter~~ | ~~Permeability measurements acquired through the use of a handheld permeameter device, also called a probe, held to the surface of a core sample~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:Basic%20Rock%20Properties.Retort | ~~Basic Rock Properties, Retort~~ | ~~Basic rock properties evaluated on an intact plug sample via a crushed rock retort technique that may include porosity, air permeability, klinkenberg permeability, water/gas/oil saturations, grain density, bulk density, plug volumetrics and weights~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:Basic%20Rock%20Properties.Routine%20Core%20Analysis | ~~Basic Rock Properties, Routine Core Analysis~~ | ~~Basic rock properties evaluated on an intact plug sample via a Routine Core Analysis (RCA) technique that may include porosity, air permeability, klinkenberg permeability, water/gas/oil saturations, grain density, bulk density, plug volumetrics and weights through various individual methods like Boyle's Law, brine saturation, Klinkenberg correction, and Dean Stark.~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:BasicRockProperties | Basic Rock Properties | Basic Rock Properties with no SubFamily can be used when a) there is no conceptually valid subfamily for a given data set, b) the valid subfamily cannot be determined (for example if legacy metadata has been lost) or c) if no effort has been made to determine and assign a relevant subfamily. | Value added. |
| partition-id:reference-data--SampleAnalysisType:BasicRockProperties.CrushedRockAnalysis | Basic Rock Properties, Crushed Rock Analysis | Basic rock properties evaluated on an intact plug sample via a Crushed Rock Analysis technique that may or may not include porosity, air permeability, water/gas/oil saturations, grain density, bulk density, plug volumetrics and weights. Crushed rock method should be specified in the remarks: GRI, TruSat, etc | Value added. |
| partition-id:reference-data--SampleAnalysisType:BasicRockProperties.DigitalRockModelling | Basic Rock Properties, Digital Rock Modelling | Starting with scans or photography (e.g. CT) of physical samples, various digital models can be created and run to measure different properties digitally. Measurements often include pore scale modelling. Other existing measured data can be used to calibrate such a digital rock model. | Value added. |
| partition-id:reference-data--SampleAnalysisType:BasicRockProperties.ProbePermeameter | Basic Rock Properties, Probe Permeameter | Permeability measurements acquired through the use of a handheld permeameter device, also called a probe, held to the surface of a core sample | Value added. |
| partition-id:reference-data--SampleAnalysisType:BasicRockProperties.Retort | Basic Rock Properties, Retort | Basic rock properties evaluated on an intact plug sample via a crushed rock retort technique that may include porosity, air permeability, klinkenberg permeability, water/gas/oil saturations, grain density, bulk density, plug volumetrics and weights | Value added. |
| partition-id:reference-data--SampleAnalysisType:BasicRockProperties.RoutineCoreAnalysis | Basic Rock Properties, Routine Core Analysis | Basic rock properties evaluated on an intact plug sample via a Routine Core Analysis (RCA) technique that may include porosity, air permeability, klinkenberg permeability, water/gas/oil saturations, grain density, bulk density, plug volumetrics and weights through various individual methods like Boyle's Law, brine saturation, Klinkenberg correction, and Dean Stark. | Value added. |
| partition-id:reference-data--SampleAnalysisType:FlowAssurance.Asphaltene | Flow Assurance Properties, Asphaltene | Asphaltene related Flow Assurance Properties such as Asphaltene Onset Pressure, Asphaltene Content, Asphaltene Deposition Rates, etc. Measured from Live Oil. This is for properties measured with methods other than Crude Assay (see Stock Tank Oil Characterization for Crude Assay). | Value added. |
| partition-id:reference-data--SampleAnalysisType:FlowAssurance.ChemicalScreening | Flow Assurance Properties, Chemical Screening | Chemical-screening measurements for stability and inhibition. Measured from Dead Oil or Live Oil.  | Value added. |
| partition-id:reference-data--SampleAnalysisType:FlowAssurance.Emulsion | Flow Assurance Properties, Emulsion | Emulsion-related Flow Assurance Properties. Measured from Dead Oil or Live Oil.  | Value added. |
| partition-id:reference-data--SampleAnalysisType:FlowAssurance.Hydrate | Flow Assurance Properties, Hydrate | Hydrate-related Flow Assurance Properties. Measured from Live Oil.  | Value added. |
| partition-id:reference-data--SampleAnalysisType:FlowAssurance.InorganicScale | Flow Assurance Properties, Inorganic Scale | Inorganic Scale-related Flow Assurance Properties. Measured from Dead Oil or Live Oil.  | Value added. |
| partition-id:reference-data--SampleAnalysisType:FlowAssurance.Naphthenate | Flow Assurance Properties, Naphthenate | Naphthenate-related Flow Assurance Properties. Measured from Dead Oil or Live Oil.  | Value added. |
| partition-id:reference-data--SampleAnalysisType:FlowAssurance.Rheology | Flow Assurance Properties, Rheology | Measurement of Rheological properties of liquids, solids, and slurries. Measured from Dead Oil or Live Oil.  | Value added. |
| partition-id:reference-data--SampleAnalysisType:FlowAssurance.Wax | Flow Assurance Properties, Wax | Wax related Flow Assurance Properties such as WAT, Wax Content (different methods), Wax Deposition, Gel Strength, etc. Measured from Dead Oil or Live Oil.  This is for properties measured with methods other than Crude Assay (see Stock Tank Oil Characterization for Crude Assay).  | Value added. |
| partition-id:reference-data--SampleAnalysisType:FlowAssuranceProperties.Asphaltene | ~~Flow Assurance Properties, Asphaltene~~ | ~~Asphaltene related Flow Assurance Properties such as Asphaltene Onset Pressure, Asphaltene Content, Asphaltene Deposition Rates, etc. Measured from Live Oil. This is for properties measured with methods other than Crude Assay (see Stock Tank Oil Characterization for Crude Assay).~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:FlowAssuranceProperties.ChemicalScreening | ~~Flow Assurance Properties, Chemical Screening~~ | ~~Chemical-screening measurements for stability and inhibition. Measured from Dead Oil or Live Oil. ~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:FlowAssuranceProperties.Emulsion | ~~Flow Assurance Properties, Emulsion~~ | ~~Emulsion-related Flow Assurance Properties. Measured from Dead Oil or Live Oil. ~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:FlowAssuranceProperties.Hydrate | ~~Flow Assurance Properties, Hydrate~~ | ~~Hydrate-related Flow Assurance Properties. Measured from Live Oil. ~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:FlowAssuranceProperties.InorganicScale | ~~Flow Assurance Properties, Inorganic Scale~~ | ~~Inorganic Scale-related Flow Assurance Properties. Measured from Dead Oil or Live Oil. ~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:FlowAssuranceProperties.Naphthenate | ~~Flow Assurance Properties, Naphthenate~~ | ~~Naphthenate-related Flow Assurance Properties. Measured from Dead Oil or Live Oil. ~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:FlowAssuranceProperties.Rheology | ~~Flow Assurance Properties, Rheology~~ | ~~Measurement of Rheological properties of liquids, solids, and slurries. Measured from Dead Oil or Live Oil. ~~ | **_Removed_** |
| partition-id:reference-data--SampleAnalysisType:FlowAssuranceProperties.Wax | ~~Flow Assurance Properties, Wax~~ | ~~Wax related Flow Assurance Properties such as WAT, Wax Content (different methods), Wax Deposition, Gel Strength, etc. Measured from Dead Oil or Live Oil.  This is for properties measured with methods other than Crude Assay (see Stock Tank Oil Characterization for Crude Assay). ~~ | **_Removed_** |

# Value Spreadsheet and Manifest

* [Reference value workbook SampleAnalysisType.1.0.0.xlsx](../../../ReferenceValues/Authoring/SampleAnalysisType.1.0.0.xlsx)
* [Manifest record SampleAnalysisType.1.0.0.json](../../../ReferenceValues/Manifests/reference-data/OPEN/SampleAnalysisType.1.0.0.json)

[Back to TOC](#TOC)

---

[//]: # "End of section Reference Data Changes"

# Links

* [Back to Milestone](README.md)
* [Back to Migration Guides](../README.md)
* [Back to Guides](../../README.md)