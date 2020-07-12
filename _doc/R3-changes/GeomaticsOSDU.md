[[TOC]]

# Geomatics OSDU 

The [two Use Cases](https://opensdu.slack.com/files/ULQSRA3CK/F016UGV5QUT/geomaticsusecase.docx)
(posted on Slack) are the foundation for this solution analysis. 
The proposal tries to sketch a short-term feasible implementation, which allows
an iterative development towards a more ideal implementation addressing the desires of 
the geomatics community.

# Use Case 1 - Global Map Visibility
Reference Diagram Use Case 1 
![](./GeomaticsUseCase1.png)
## 2,3 Interactions with Geodetic Definitions Catalog API
After the initial ingestion (1), data have to be associated to a CRS reference
so that the persisted, original coordinates are well defined and ready for coordinate 
operations should they be required.

There is an enormous bandwidth of precision in the incoming data CRS definitions
reaching from just CRS names, EPSG numbers to exact definitions in modern exchange formats
(e.g. Energistics MLs, IOGP Pn/11).

The _Geodetic Definitions Catalog API_ can play a role in (2), (3) by supporting queries 
by name, EPSG codes and area of use. The standard contents is provided by IOGP's 
[EPSG GeoRepository API](https://apps.epsg.org/api/swagger/ui/index). Custom contents
is added by OSDU customers.

### Initial CRS Catalog schema
The initial minimal catalog structure is proposed in the 
[CoordinateReferenceSystem](../../E-R/reference-data/CoordinateReferenceSystem.1.0.0.md).