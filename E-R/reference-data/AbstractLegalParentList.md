# Parent List
A list of entity IDs in the data ecosystem, which act as legal parents to the current entity.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
Parents[]| |string|optional|Parents|An array of none, one or many entity references in the data ecosystem, which identify the source of data in the legal sense. Example: the 'parents' will be queried when e.g. the subscription of source data services is terminated; access to the derivatives is also terminated.|(No pattern)|(No format)|[]
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractLegalParentList
 
![AbstractLegalParentList](AbstractLegalParentList.png)
 
 
[Back to Overview README](../README.md)
 