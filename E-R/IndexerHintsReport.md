<a name="TOC"></a>
### Table of Contents
 
[[_TOC_]]
 
# About Indexer Hints 
 
OSDU Data Definitions decorates arrays of objects with hints to the (Elastic) indexer. The hints refer to Elastic terminology. Further documentation is available via the following links:
* **object** (which is also the default), see [Elastic documentation for `object`](https://www.elastic.co/guide/en/elasticsearch/reference/master/object.html#object)
* **flattened**, see [Elastic documentation for `flattened`](https://www.elastic.co/guide/en/elasticsearch/reference/master/flattened.html#flattened)
* **nested**, see [Elastic documentation for `nested`](https://www.elastic.co/guide/en/elasticsearch/reference/master/nested.html#nested)
 
# Indexer Hints per Kind
 

[Back to TOC](#TOC)

## work-product
|Kind|Cumulative Name|Indexer Hint|Comment|
|----|----|----|----|
|&rarr; [osdu:wks:work-product--WorkProduct:1.0.0](work-product/WorkProduct.1.0.0.md)|data.LineageAssertions[]|object (default)|-|

[Back to TOC](#TOC)