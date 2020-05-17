# AbstractFacilitySpecification
A property, characteristic, or attribute about a facility that is not described explicitly elsewhere.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
EffectiveDateTime| |string|optional|Effective Date Time|The date and time at which the facility specification instance becomes effective.|(No pattern)|date-time|(No example)
TerminationDateTime| |string|optional|Termination Date Time|The date and time at which the facility specification instance is no longer in effect.|(No pattern)|date-time|(No example)
FacilitySpecificationQuantity| |number|optional|Facility Specification Quantity|The value for the specified parameter type.|(No pattern)|(No format)|(No example)
FacilitySpecificationDateTime| |string|optional|Facility Specification Date Time|The actual date and time value of the parameter.|(No pattern)|date-time|(No example)
FacilitySpecificationIndicator| |boolean|optional|Facility Specification Indicator|The actual indicator value of the parameter.|(No pattern)|(No format)|(No example)
FacilitySpecificationText| |string|optional|Facility Specification Text|The actual text value of the parameter.|(No pattern)|(No format)|(No example)
UnitOfMeasureID referring to [UnitOfMeasure](UnitOfMeasure.md)| |string|optional|Unit Of Measure Id|The unit for the quantity parameter, like metre (m in SI units system) for quantity Length.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$|(No format)|(No example)
ParameterTypeID referring to [ParameterType](ParameterType.md)| |string|optional|Parameter Type Id|Parameter type of property or characteristic.|^srn:&lt;namespace&gt;:reference-data\/ParameterType:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractFacilitySpecification
 
![AbstractFacilitySpecification](AbstractFacilitySpecification.png)
 
 
[Back to Overview README](../README.md)
 