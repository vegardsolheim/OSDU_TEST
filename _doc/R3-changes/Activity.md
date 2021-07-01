# Activity Abstraction
## Changes
### 1. `ActivityTemplate`
Moved work-product-component/ActivityTemplate to [master-data/ActivityTemplate.1.0.0.xlsx](../../Proposals/master-data/ActivityTemplate.1.0.0.xlsx).
* Rationale: activity templates are the invariants and stand above the Activity instances, 
  from which they are referred to.
* Rationale: it feels more natural for master-data projects to refer to master-data ActivityTemplate.

### 2. `Activity` Abstraction
#### 2.1 Abstraction for work-product-components `AbstractWPCActivity`
The activity specific 'payload' moves into the reusable
[abstract/AbstractWPCActivity.1.0.0.xlsx](../../Proposals/abstract/AbstractWPCActivity.1.0.0.xlsx).
There are two parent relationships
1. to [`ParentProjectID`](../../Authoring/abstract/AbstractWPCActivity.1.0.0.json#L15) allowing
   projects and surveys to be a target.
1. to [`ParentActivityID`](../../Authoring/abstract/AbstractWPCActivity.1.0.0.json#L21) allowing 
   any other type of work-product-component/*Activity.    

Further properties:
1. `ActivityTemplateID` relates to an ActivityTemplate instance.
1. `Parameters` an array of [abstract/AbstractActivityParameter.1.0.0.xlsx](../../Proposals/abstract/AbstractActivityParameter.1.0.0.xlsx)

#### 2.2 Abstraction for projects
To keep symmetry with the work-product-component style abstraction, 
[abstract/AbstractWPCActivity.1.0.0.xlsx](../../Proposals/abstract/AbstractWPCActivity.1.0.0.xlsx) is created. 
It has only one relationship 
1. to [`ParentProjectID`](../../Authoring/abstract/AbstractProjectActivity.1.0.0.json#L15) allowing
   projects and surveys to be a target.

Further properties:
1. `ActivityTemplateID` relates to an ActivityTemplate instance.
1. `Parameters` an array of [abstract/AbstractActivityParameter.1.0.0.xlsx](../../Proposals/abstract/AbstractActivityParameter.1.0.0.xlsx)

Changed entity types 'deriving' from Project:
* [`SeismicAcquisitionProject`](../../Authoring/master-data/SeismicAcquisitionProject.1.0.0.json)
* [`SeismicProcessingProject`](../../Authoring/master-data/SeismicProcessingProject.1.0.0.json)
* [`Seismic2DInterpretationSurvey`](../../Authoring/master-data/Seismic2DInterpretationSurvey.1.0.0.json)
* [`Seismic3DInterpretationSurvey`](../../Authoring/master-data/Seismic3DInterpretationSurvey.1.0.0.json)

All of the above include [`AbstractProjectActivity`](../../Authoring/abstract/AbstractProjectActivity.1.0.0.json),

### 3. Concrete `Activity`
[work-product-component/Activity.1.0.0.xlsx](../../Proposals/work-product-component/Activity.1.0.0.xlsx) has no
individual properties as it derives all properties from `AbstractWPCActivity`, see
[work-product-component/Activity.1.0.0.json](../../Authoring/work-product-component/Activity.1.0.0.json)

### 4 `ActivityParameter`
Should it be renamed to `AbstractActivityParameter`? See 
[abstract/AbstractActivityParameter.1.0.0.xlsx](../../Proposals/abstract/AbstractActivityParameter.1.0.0.xlsx).

1. Added "`*`" as any-group-type and AnyObject so that `data.Parameters[].DataObjectParameter`
can hold a relationship to the object - and is recognized as relationship in the E-R diagrams
1. Added "`*`" as any-group-type and AnyObject so that `data.Parameters[].Key[].ObjectParameterKey` 
can hold a relationship to the object - and is recognized as relationship in the E-R diagrams.
