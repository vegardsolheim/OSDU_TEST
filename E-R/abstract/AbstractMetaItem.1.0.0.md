<a name="TOC"></a>
### Table of Contents

[[_TOC_]]

# Frame of Reference Meta Data Item 
A meta data item, which allows the association of named properties or property values to a Unit/Measurement/CRS/Azimuth/Time context.
* Link to &rarr; [Authoring Schema AbstractMetaItem.1.0.0](../../Authoring/abstract/AbstractMetaItem.1.0.0.json)
* Link to &rarr; [Generated Schema AbstractMetaItem.1.0.0](../../Generated/abstract/AbstractMetaItem.1.0.0.json)
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
## Table of Frame of Reference Meta Data Item Properties (Version 1.0.0)
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
Kind| |const string|required|UOM Reference Kind|The kind of reference, 'Unit' for FrameOfReferenceUOM.|Unit|(No format)|Unit
Name| |string|optional|UOM Unit Symbol|The unit symbol or name of the unit.|(No pattern)|(No format)|ft[US]
PersistableReference| |string|required|UOM Persistable Reference|The self-contained, persistable reference string uniquely identifying the Unit.|(No pattern)|(No format)|{&quot;abcd&quot;:{&quot;a&quot;:0.0,&quot;b&quot;:1200.0,&quot;c&quot;:3937.0,&quot;d&quot;:0.0},&quot;symbol&quot;:&quot;ft[US]&quot;,&quot;baseMeasurement&quot;:{&quot;ancestry&quot;:&quot;L&quot;,&quot;type&quot;:&quot;UM&quot;},&quot;type&quot;:&quot;UAD&quot;}
UnitOfMeasureID &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)| |string|optional|Unit Of Measure Id|SRN to unit of measure reference.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$ &rarr; [UnitOfMeasure](../reference-data/UnitOfMeasure.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/UnitOfMeasure:Energistics_UoM_ftUS:
PropertyNames[]| |string|optional|UOM Property Names|The list of property names, to which this meta data item provides Unit context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|[&quot;HorizontalDeflection.EastWest&quot;, &quot;HorizontalDeflection.NorthSouth&quot;]
Kind| |const string|required|CRS Reference Kind|The kind of reference, constant 'CRS' for FrameOfReferenceCRS.|CRS|(No format)|CRS
Name| |string|optional|CRS Name|The name of the CRS.|(No pattern)|(No format)|NAD27 * OGP-Usa Conus / North Dakota South [32021,15851]
PersistableReference| |string|required|CRS Persistable Reference|The self-contained, persistable reference string uniquely identifying the CRS.|(No pattern)|(No format)|{&quot;authCode&quot;:{&quot;auth&quot;:&quot;EPSG&quot;,&quot;code&quot;:&quot;32615&quot;},&quot;type&quot;:&quot;LBC&quot;,&quot;ver&quot;:&quot;PE_10_3_1&quot;,&quot;name&quot;:&quot;WGS_1984_UTM_Zone_15N&quot;,&quot;wkt&quot;:&quot;PROJCS[\&quot;WGS_1984_UTM_Zone_15N\&quot;,GEOGCS[\&quot;GCS_WGS_1984\&quot;,DATUM[\&quot;D_WGS_1984\&quot;,SPHEROID[\&quot;WGS_1984\&quot;,6378137.0,298.257223563]],PRIMEM[\&quot;Greenwich\&quot;,0.0],UNIT[\&quot;Degree\&quot;,0.0174532925199433]],PROJECTION[\&quot;Transverse_Mercator\&quot;],PARAMETER[\&quot;False_Easting\&quot;,500000.0],PARAMETER[\&quot;False_Northing\&quot;,0.0],PARAMETER[\&quot;Central_Meridian\&quot;,-93.0],PARAMETER[\&quot;Scale_Factor\&quot;,0.9996],PARAMETER[\&quot;Latitude_Of_Origin\&quot;,0.0],UNIT[\&quot;Meter\&quot;,1.0],AUTHORITY[\&quot;EPSG\&quot;,32615]]&quot;}
CoordinateReferenceSystemID &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.0.0.md)| |string|optional|Coordinate Reference System Id|SRN to CRS reference.|^srn:&lt;namespace&gt;:reference-data\/CoordinateReferenceSystem:[^:]+:[0-9]*$ &rarr; [CoordinateReferenceSystem](../reference-data/CoordinateReferenceSystem.1.0.0.md)|(No format)|srn:&lt;namespace&gt;:reference-data/CoordinateReferenceSystem:EPSG.32615:
PropertyNames[]| |string|optional|CRS Property Names|The list of property names, to which this meta data item provides CRS context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|[&quot;KickOffPosition.X&quot;, &quot;KickOffPosition.Y&quot;]
Kind| |const string|required|DateTime Reference Kind|The kind of reference, constant 'DateTime', for FrameOfReferenceDateTime.|DateTime|(No format)|DateTime
Name| |string|optional|DateTime Name|The name of the DateTime format and reference.|(No pattern)|(No format)|UTC
PersistableReference| |string|required|DateTime Persistable Reference|The self-contained, persistable reference string uniquely identifying DateTime reference.|(No pattern)|(No format)|{&quot;format&quot;:&quot;yyyy-MM-ddTHH:mm:ssZ&quot;,&quot;timeZone&quot;:&quot;UTC&quot;,&quot;type&quot;:&quot;DTM&quot;}
PropertyNames[]| |string|optional|DateTime Property Names|The list of property names, to which this meta data item provides DateTime context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|[&quot;Acquisition.StartTime&quot;, &quot;Acquisition.EndTime&quot;]
Kind| |const string|required|AzimuthReference Reference Kind|The kind of reference, constant 'AzimuthReference', for FrameOfReferenceAzimuthReference.|AzimuthReference|(No format)|AzimuthReference
Name| |string|optional|AzimuthReference Name|The name of the CRS or the symbol/name of the unit.|(No pattern)|(No format)|TrueNorth
PersistableReference| |string|required|AzimuthReference Persistable Reference|The self-contained, persistable reference string uniquely identifying AzimuthReference.|(No pattern)|(No format)|{&quot;code&quot;:&quot;TrueNorth&quot;,&quot;type&quot;:&quot;AZR&quot;}
PropertyNames[]| |string|optional|AzimuthReference Property Names|The list of property names, to which this meta data item provides AzimuthReference context to. Data structures, which come in a single frame of reference, can register the property name, others require a full path like "Data.StructureA.PropertyB" to define a unique context.|(No pattern)|(No format)|[&quot;Bearing&quot;]
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
 
# E-R Diagram Frame of Reference Meta Data Item
 
![AbstractMetaItem.1.0.0](../_diagrams/abstract/AbstractMetaItem.1.0.0.png)
 
 
[Back to Overview README](../README.md) --- [Back to TOC](#TOC)
 
# Copyright Notice
_**Copyright 2020, The Open Group**_ <br/>
_Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the License. You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0 . Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License._