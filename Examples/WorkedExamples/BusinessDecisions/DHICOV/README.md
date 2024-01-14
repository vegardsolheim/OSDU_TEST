<a name="TOC">Table of Contents</a>

[[_TOC_]]

# Direct Hydrocarbon Indicator Chance of Validity (DHI COV) 

A direct hydrocarbon indicator (DHI) is a seismic anomaly that suggests the presence of hydrocarbons in an oil or gas reservoir. It is caused by a change in the acoustic properties of the rock due to the displacement of water by oil or gas in the pore space and the seismic response can differ depending on the density of the fluids, pressure, and porosity of the rock. DHIs are useful for geologically de-risking the potential drilling program for exploration wells.

The Chance of Validity (COV) is the percent chance that something has for being valid or realistic. In this case, the DHI COV is a percent chance that the seismic response is able to depict accurately the trapped hydrocarbons in the subsurface. 

## 1. Background

>_In order to trust a decision, we need to understand what went into it. This requires that we capture the input data, the people involved, the methods used, and any other parameters or insights at each state leading up to a business decision and ultimately the business outcome with any learnings._ <br>
>_-Ryan Jarvis_

The business use case for a DHICOV highlights the use of 4 general activity states in a simple workflow succession:
<br>
```mermaid
  flowchart LR
     A["Initial Case"] --> B[Technical Decision] --> C[Business Decision] --> D[Business Outcome]
```
<br>
Using the business decision schema, we can capture the common set metadata for any decision. 

<details>

<summary markdown="span">Business Decision Schema Metadata <br>View an example of the common metadata used to capture a decision</summary>

#Common Business Decision Schema 
<OsduImportJSON>[Full example record for DHI COV Initial case ActivityTemplate](master-data/DHICOV_InitialCase.json#only.data.ActivityTemplateID|Parameters[3])</OsduImportJSON>

```json
{
  "data": {
    "ActivityTemplateID": "namespace:master-data--ActivityTemplate:DHICOV_InitialCase_Template:",
    "Parameters": [
      {
        "Title": "Predicted Reservoir Age",
        "Index": 4,
        "Selection": "Required Project Activity Element for DHICOV",
        "DataObjectParameter": "namespace:reference-data-ChronoStratigraphy:GTS2020.Phanerozoic.Mesozoic.Cretaceous.LateCretaceous:",
        "ParameterKindID": "namespace:reference-data--ParameterKind:DataObject:"
      }
    ]
  }
}
```

For specific business use cases such as the DHICOV, there tends to be additional metadata that we want to capture for each activity state. The business decisions framework utilizes the activity template to give us the flexibility to standardize any additional metadata within an array of key parameters without having to modify the common business decisions schema. 



Below is an example of how each activity state of the DHICOV contains a common set of standard metadata available in the schema, as well as a custom list of key parameters unique to each activity state.
 
<br>
![DHICOV Activity States](./images/DHICOV_ActivityStates.png)
<br>

Each activity state will necessarily capture different information during a phase of the decision process stored as seperate JSON files. 

Each activity can also represent a single scenario, but more often than not in practice, we will need to capture multiple scenarios for each activity. For Example, It is common to produce a high side, most likely, and low side scenarios to express options and represent different possible outcomes.


<details>

<summary markdown="span">DHICOV Example Output</summary>
The DHICOV outcome might be as simple as a 35% chance the DHI is valid as shown below, but that result is only one part of what is truely needed to capture the context of a decision. 
<br><br>
    While the DHI COV result is a percentage between 0% and 100% - 100% being the highest likelyhood and 0 being the lowest that the DHI is real and represents hydrocarbons in the subsuface expressed through the contrast of amplitudes across seismic traces and depth.

```mermaid
pie
  title % DHI COV
  "Invalid" : 65
  "COV" : 35
```
</details>

## 2. Initial Case

Some narrative?

In the expandable section below, please find one of the DHICOV specific parameters called out. This may be an ad-hoc
parameter recording, or, as in this case, a parameter also declared in the activity template.

<details>

<summary markdown="span">Relationship to ActivityTemplate,<br>Parameter Example, Initial Case, "Predicted Reservoir Age</summary>

<OsduImportJSON>[Full example record for DHI COV Initial case ActivityTemplate](master-data/DHICOV_InitialCase.json#only.data.ActivityTemplateID|Parameters[3])</OsduImportJSON>

```json
{
  "data": {
    "ActivityTemplateID": "namespace:master-data--ActivityTemplate:DHICOV_InitialCase_Template:",
    "Parameters": [
      {
        "Title": "Predicted Reservoir Age",
        "Index": 4,
        "Selection": "Required Project Activity Element for DHICOV",
        "DataObjectParameter": "namespace:reference-data-ChronoStratigraphy:GTS2020.Phanerozoic.Mesozoic.Cretaceous.LateCretaceous:",
        "ParameterKindID": "namespace:reference-data--ParameterKind:DataObject:"
      }
    ]
  }
}
```

</details>

The activity template parameter definition will look like:

<details>

<summary markdown="span">ActivityTemplate Parameter Example, Initial Case, "Predicted Reservoir Age"</summary>

<OsduImportJSON>[Full ActivityTemplate example record for DHI COV Initial case](master-data/DHICOV_InitialCase_template.json#only.data.Parameters[3])</OsduImportJSON>

```json
{
  "data": {
    "Parameters": [
      {
        "Title": "Predicted Reservoir Age",
        "AllowedParameterKind": "partition-id:reference-data--ParameterKind:DataObject:",
        "IsInput": true,
        "IsOutput": false,
        "DataObjectContentType": [
          "reference-data-ChronoStratigraphy"
        ],
        "MaxOccurs": 1,
        "MinOccurs": 1
      }
    ]
  }
}
```

</details>


## 3. Technical Decision

## 4. Business Decision

## 5. Business Outcome

---

[&rarr; Back to TOC](#TOC)