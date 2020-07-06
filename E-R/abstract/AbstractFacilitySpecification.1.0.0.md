<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# AbstractFacilitySpecification 
A property, characteristic, or attribute about a facility that is not described explicitly elsewhere.
* Link to &rarr; [Authoring Schema AbstractFacilitySpecification.1.0.0](../../Authoring/abstract/AbstractFacilitySpecification.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractFacilitySpecification.1.0.0](../../Generated/abstract/AbstractFacilitySpecification.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of AbstractFacilitySpecification Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the facility specification instance becomes effective.|(No pattern)|date-time|(No example)
TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the facility specification instance is no longer in effect.|(No pattern)|date-time|(No example)
FacilitySpecificationQuantity| |number|optional|Facility Specification Quantity|The value for the specified parameter type.|(No pattern)|(No format)|(No example)
FacilitySpecificationDateTime| |string|optional|Facility Specification Date Time|The actual date and time value of the parameter.|(No pattern)|date-time|(No example)
FacilitySpecificationIndicator| |boolean|optional|Facility Specification Indicator|The actual indicator value of the parameter.|(No pattern)|(No format)|(No example)
FacilitySpecificationText| |string|optional|Facility Specification Text|The actual text value of the parameter.|(No pattern)|(No format)|(No example)
UnitOfMeasureID &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure Id|The unit for the quantity parameter, like metre (m in SI units system) for quantity Length.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$ &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|(No example)
ParameterTypeID &rarr; [ParameterType](../reference-data/ParameterType.1.0.0.md)| |string|optional|Parameter Type Id|Parameter type of property or characteristic.|^srn:&lt;namespace&gt;:reference-data\/ParameterType:[^:]+:[0-9]*$ &rarr; [ParameterType](../reference-data/ParameterType.1.0.0.md)|(No format)|(No example)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram AbstractFacilitySpecification
 
![AbstractFacilitySpecification.1.0.0](../_diagrams/abstract/AbstractFacilitySpecification.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 