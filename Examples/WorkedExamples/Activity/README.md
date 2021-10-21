[[_TOC_]]

# Worked Examples, Activity
The examples are based on the following scenario of constant contacts, and a horizon for 
top reservoir.
![Scenario.png](Illustrations/Scenario.png)

## Simple Example
Starting with the simplest possible case, here the 'Compute volume above contact' activity:

![SimpleActivity.png](Illustrations/SimpleActivity.png)

The H1 Horizon is the single representation of the Horizon, the contact depth at 1500 m is
the single contact depth.

### Activity Record
The example record [Activity_Simple](Activity_Simple.1.0.0.json) reflects this case. The 
two inputs and single output are recorded in the 
[Parameters array](Activity_Simple.1.0.0.json#L49):
* Input [H1 Horizon](Activity_Simple.1.0.0.json#L51)
* Input [1500 Contact Depth](Activity_Simple.1.0.0.json#L58)
* Output [Volume 8200](Activity_Simple.1.0.0.json#L66)

The activity can be related to a TemplateActivity:

### TemplateActivity Record
**The `Title` values in the Parameters array must match.**

TemplateActivity is a master-data item and can be referred to by many activity runs, 
see [ActivityTemplateID](Activity_Simple.1.0.0.json#L47). The expected inputs and 
outputs are declared in the [Parameters array](ActivityTemplate_Simple.1.0.0.json#36):
* [Horizon Above Contact](ActivityTemplate_Simple.1.0.0.json#L41) as a relationship to 
  an [object of type](ActivityTemplate_Simple.1.0.0.json#L43) `DataObjectContentType` 
  as `work-product-component--SeismicHorizon`.
* [Contact Depth](ActivityTemplate_Simple.1.0.0.json#L52) as a number of type double.
* [Volume above Contact](ActivityTemplate_Simple.1.0.0.json#L61)

# Non-trivial Example

This time the list of inputs and outputs is dynamic. A number of optional horizons
are defined, which can be processed in an uncertainty scenario. Simultaneously, the
volume can be computed against multiple contacts.

![NonTrivialActivity.png](Illustrations/NonTrivialActivity.png)

### TemplateActivity Record

The `ActivityTemplate` for this non-trivial activity has four parameters types declared,
all of them as arrays with unlimited number of elements, minimum 1 though:
1. ["Horizon Above Contact"](ActivityTemplate_NonTrivial.1.0.0.json#L37) input SeismicHorizon
1. ["Contact Depth"](ActivityTemplate_NonTrivial.1.0.0.json#L48) - input double value
1. ["Fluid Volume above Contact"](ActivityTemplate_NonTrivial.1.0.0.json#L57) - output double value
1. ["Fluid Statistics"](ActivityTemplate_NonTrivial.1.0.0.json#L64) - output FluidStatistics 
   (assumed work-product-component)
   
### Activity Record

The [Activity record](Activity_NonTrivial.1.0.0.json) picks up the parameter definitions 
from the [ActivityTemplate](ActivityTemplate_NonTrivial.1.0.0.json).
1. Inputs
   1. "Horizon Above Contact"
      1. [H1](Activity_NonTrivial.1.0.0.json#L50) object reference
      1. [H2](Activity_NonTrivial.1.0.0.json#L58) object reference
      1. [H3](Activity_NonTrivial.1.0.0.json#L66) object reference
   1. "Contact Depth"
      1. [GOC](Activity_NonTrivial.1.0.0.json#L74) number
      1. [GOC](Activity_NonTrivial.1.0.0.json#L88) number
1. Outputs
   1. "Fluid Volume above Contact"
      1. [H1, Oil](Activity_NonTrivial.1.0.0.json#L102) number
      1. [H2, Oil](Activity_NonTrivial.1.0.0.json#L116) number
      1. [H3, Oil](Activity_NonTrivial.1.0.0.json#L130) number
      1. [H1, Gas](Activity_NonTrivial.1.0.0.json#L144) number
      1. [H2, Gas](Activity_NonTrivial.1.0.0.json#L158) number
      1. [H3, Gas](Activity_NonTrivial.1.0.0.json#L172) number
   1. "Fluid Statistics"
      1. [Oil](Activity_NonTrivial.1.0.0.json#L186) object reference
      1. [Gas](Activity_NonTrivial.1.0.0.json#L200) object reference
  
# Building Workflows

Using `ActivityTemplate` and `ActivityTemplateArc` enables the construction
of workflows, i.e. chaining activities and binding the output (Parameters array elements) 
to input (Parameters array elements).

The use case has two activities (1) and (3), which are linked. The output of (1)
is used by (3).

![Workflow_1_3.png](Illustrations/Workflow_1_3.png)

1. Seismic Processing [ActivityTemplate](ActivityTemplate_SeismicProcessing.1.0.0.json)
1. _**ActivityTemplateArc**_ [ActivityTemplateArc](ActivityTemplateArc_1.1.0.0.json) <br>
   This 'arc' links two outputs from the producing activity template to the inputs
   of the consuming activity template. This is by reference to the ActivityTemplate record
   `id`s and the ActivityTemplate's `data.Parameters[].Title` references.
   * Output SeismicTraceData to [Depth Conversion input](ActivityTemplateArc_1.1.0.0.json#L40) 
   * Output Velocity to [Depth Conversion Velocity input](ActivityTemplateArc_1.1.0.0.json#L46) 
1. Depth Conversion [ActivityTemplate](ActivityTemplate_SeismicDepthConversion.1.0.0.json)
1. The following `ActivityArcs` [element](ActivityTemplateArc_1.1.0.0.json#L54) is
   **redundant**, however included here to demonstrate that `ActivityTemplate`
   instances can be linked - even in a non-linear way by of pairs **without** sharing
   outputs and inputs. 