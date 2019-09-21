# PersistableReference (Main class)<a name="persistable_reference"></a>
**Persistable Reference**\
*The schema for PersistableReferences of various specializations. The only property is the type 'type', which can be used to parse into a specific class.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
type|string|Type of Persistable Reference|The type identifier, fixed for a specific type'.|Yes|Enumeration: LBC; EBC; CC; ST; CT; AOU; UM; USO; UAD; DTM; DAT|-|-

## Type Mapping
`type` Code|Category|Specialized Class 
-----------|--------|--------- 
`LBC`|Spatial Reference|[Late-bound Coordinate Reference System](#lateBoundCRS)
`EBC`|Spatial Reference|[Early-bound Coordinate Reference System](#earlyBoundCRS)
`CC`|Spatial Reference|[Compound Coordinate Reference System](#compoundCRS)
`ST`|Spatial Reference|[Single Cartographic Transformation](#singleCT)
`CT`|Spatial Reference|[Compound Cartographic Transformation](#compoundCT)
`AOU`|Spatial Reference|[Area of Use](#area)
`UM`|Unit of Measure|[Measurement](#measurement)
`USO`|Unit of Measure|[Unit (expressed by scale and offset](#unitSO)
`UAD`|Unit of Measure|[Unit (expressed by A,B,C,D coefficients](#unitABCD)
`DAT`|Date and Time|[Date](#date)
`DTM`|Date and Time|[Date-Time](#dateTime)


### abcd (Partial class)<a name="abcd"></a>
**ABCD**\
*ABCD parameter container.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
a|number|A|The A parameter; formula: y = (A+B*x)/(C+D*x)|Yes|2298.35|-|-
b|number|B|The B parameter; formula: y = (A+B*x)/(C+D*x)|Yes|5.0|-|-
c|number|C|The C parameter; formula: y = (A+B*x)/(C+D*x)|Yes|9.0|-|-
d|number|D|The D parameter; formula: y = (A+B*x)/(C+D*x)|Yes|0.0|-|-


### area (Partial class)<a name="area"></a>
**Area of Use**\
*Area of use consisting of a bounding box in latitude and longitude WGS 84.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
authCode|[authCode](#authCode)|Authority Code|The authority code for this item.|No|-|-|-
boundBox|[boundBox](#boundBox)|Bounding Box|The bounding box in latitude and longitude WGS 84 based.|Yes|-|-|-
type|string|Type of Persistable Reference|The type identifier, fixed to 'AOU'.|Yes|Enumeration: AOU|AOU|-


### authCode (Partial class)<a name="authCode"></a>
**Authority Code**\
*The AuthorityCode for this item.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
auth|string|Authority|The name of the authority issuing the code. Usually a string but it can be NULL for transient items.|Yes|EPSG|NULL|-
code|string|Code|The code issued by the authority. Usually a number but it can be NULL for transient items.|Yes|4326|NULL|-


### boundBox (Partial class)<a name="boundBox"></a>
**WGS 84 Bounding Box**\
*WGS 84 bounding box in latitude longitude.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
latMax|number|Latitude Upper|The upper or maximum latitude limit in degrees. Value range from South -90 to 90 North.|Yes|-|-|-
latMin|number|Latitude Lower|The lower or minimum latitude limit in degrees. Value range from South -90 to 90 North.|Yes|-|-|-
lonMax|number|Longitude Right|The right longitude limit in degrees; the longitude can wrap around the datum line - then 'lonMax' is not the maximum longitude. Value range [-180,...,180] degrees from Greenwich.|Yes|-|-|-
lonMin|number|Longitude Left|The left longitude limit in degrees; the longitude can wrap around the datum line - then 'lonMin' is not the minimum longitude. Value range [-180,...,180] degrees from Greenwich.|Yes|-|-|-


### compoundCRS (Partial class)<a name="compoundCRS"></a>
**Compound CRS**\
*Compound coordinate reference system aggregating a horizontal to a vertical CRS.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
authCode|[authCode](#authCode)|Authority Code|The authority code for this item.|No|-|-|-
horzEarlyBoundCRS|[earlyBoundCRS](#earlyBoundCRS)|Horizontal early-bound CRS|The horizontal CRS of a Compound CRS as early-bound CRS. If 'horzEarlyBoundCRS' is non-null, 'horzLateBoundCRS' must be null.|No|-|-|-
horzLateBoundCRS|[lateBoundCRS](#lateBoundCRS)|Horizontal late-bound CRS|The horizontal CRS of a Compound CRS as late-bound CRS. If 'horzLateBoundCRS' is non-null, 'horzEarlyBoundCRS' must be null.|No|-|-|-
name|string|CRS Name|The name of the compound coordinate reference system.|Yes|WGS 84 / UTM zone 35N + EGM96 height|-|-
type|string|Type of Persistable Reference|The type identifier. fixed to 'CC'.|Yes|Enumeration: CC|CC|-
ver|string|Version|The engine version issuing the definition.|No|PE_10_3_1|-|-
vertEarlyBoundCRS|[earlyBoundCRS](#earlyBoundCRS)|Vertical early-bound CRS|The vertical CRS of the Compound CRS as early-bound CRS. If 'vertEarlyBoundCRS' is non-null, 'vertLateBoundCRS' must be null.|No|-|-|-
vertLateBoundCRS|[lateBoundCRS](#lateBoundCRS)|Vertical late-bound CRS|The vertical CRS of the Compound CRS as late-bound CRS. If 'vertLateBoundCRS' is non-null, 'vertEarlyBoundCRS' must be null.|No|-|-|-


### compoundCT (Partial class)<a name="compoundCT"></a>
**Compound CT**\
*Compound cartographic transformation.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
authCode|[authCode](#authCode)|Authority Code|The authority code for this item.|No|-|-|-
cts|array of [singleCT](#singleCT)|Transformation List |The ordered list of cartographic transformations.|Yes|-|-|-
name|string|Compound CT Name|The name of the compound cartographic transformation.|Yes|Fallback NAD27 to WGS 84 (79)/NAD27 to WGS 84 (33)|-|-
policy|string|Policy|The transformation policy - concatenated or fallback.|Yes|Enumeration: Fallback; Concatenated|-|-
type|string|Type of Persistable Reference|The type identifier, fixed to 'CT'.|Yes|Enumeration: CT|CT|-
ver|string|Version|The engine version issuing the definition.|No|PE_10_3_1|-|-


### date (Partial class)<a name="date"></a>
**Date**\
*A set of references describing date reference.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
format|string|Date Format|The date format specification follows https://docs.microsoft.com/en-us/dotnet/standard/base-types/custom-date-and-time-format-strings.|No|yyyy-MM-dd; M/d/yyyy|-|-
type|string|Type of Persistable Reference|The type identifier. Fixed to 'DAT'.|Yes|Enumeration: DAT|DAT|-


### dateTime (Partial class)<a name="dateTime"></a>
**Date Time**\
*A set of references describing date-time and time zone references.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
format|string|Date/Time Format|The date-time format specification follows https://docs.microsoft.com/en-us/dotnet/standard/base-types/custom-date-and-time-format-strings.|No|yyyy-MM-ddTHH:mm:ss.ffffffZ; HH:mm:ss M/d/yyyy|-|-
timeZone|string|Time Zone|The time zone reference specification. For data in UTC or with UTC offset this is 'UTC' or the serialized Windows TimeZoneInfo.|No|UTC; Antarctica/South Pole Standard Time;720;(GMT+12:00) Antarctica/South Pole;Antarctica/South Pole Standard Time;Antarctica/South Pole Daylight Time;[10:01:1989;12:31:9999;60;[0;02:00:00;10;1;0;];[0;02:00:00;3;3;0;];];|-|-
type|string|Type of Persistable Reference|The type identifier. Fixed to 'DTM'.|Yes|Enumeration: DTM|DTM|-


### earlyBoundCRS (Partial class)<a name="earlyBoundCRS"></a>
**Early-bound CRS**\
*Early-bound coordinate reference system, i.e. a CRS with a transformation binding to WGS 84*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
authCode|[authCode](#authCode)|Authority Code|The authority code for this item.|No|-|-|-
compoundCT|[compoundCT](#compoundCT)|Compound Transformation|Compound transformation, which binds the late-bound CRS (lbCRS) to WGS 84. If absent, a single transformation (singleCT) must be present.|No|-|-|-
lateBoundCRS|[lateBoundCRS](#lateBoundCRS)|Late-bound CRS|Late-bound CRS, which is bound to a single (singleCT) or compound (compoundCT) transformation to WGS 84.|Yes|-|-|-
name|string|CRS Name|The name of the early-bound coordinate reference system.|Yes|ED50 * EPSG-Nor N62 2001 / UTM zone 31N [23031,1612]|-|-
singleCT|[singleCT](#singleCT)|Single Transformation|Single Transformation, which binds the late-bound CRS (lbCRS) to WGS 84. If absent, a compound transformation (compoundCT) must be present.|No|-|-|-
type|string|Type of Persistable Reference|The type identifier, fixed to 'EBC'.|Yes|Enumeration: EBC|EBC|-
ver|string|Version|The engine version issuing the definition.|No|PE_10_3_1|-|-


### genericCRS (Partial class)<a name="genericCRS"></a>
**Generic CRS**\
*Generic coordinate reference system, either a late-bound, early-bound CRS or compound CRS.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
authCode|[authCode](#authCode)|Authority Code|The authority code for this item.|No|-|-|-
compoundCT|[compoundCT](#compoundCT)|Compound Transformation|Compound transformation, which binds the late-bound CRS (lb) to WGS 84. If absent, a single transformation (singleCT) must be present. Only present for 'type' == 'EBC'|No|-|-|-
horzEarlyBoundCRS|[earlyBoundCRS](#earlyBoundCRS)|Horizontal early-bound CRS|The horizontal CRS of a Compound CRS as early-bound CRS. Only present for 'type' == 'CC'. If 'horzEarlyBoundCRS' is non-null, 'horzLateBoundCRS' must be null.|No|-|-|-
horzLateBoundCRS|[lateBoundCRS](#lateBoundCRS)|Horizontal late-bound CRS|The horizontal CRS of a Compound CRS as late-bound CRS. Only present for 'type' == 'CC'. If 'horzLateBoundCRS' is non-null, 'horzEarlyBoundCRS' must be null.|No|-|-|-
lateBoundCRS|[lateBoundCRS](#lateBoundCRS)|Late-bound CRS|Late-bound CRS, which is bound to a single (singleCT) or compound (compoundCT) transformation to WGS 84. Only present for 'type' == 'EBC'.|No|-|-|-
name|string|CRS Name|The name of the generic coordinate reference system.|No|ED50 * EPSG-Nor N62 2001 / UTM zone 31N [23031,1612]|-|-
singleCT|[singleCT](#singleCT)|Single Transformation|Single Transformation, which binds the late-bound CRS (lb) to WGS 84. If absent, a compound transformation (compoundCT) must be present. Only present for 'type' == 'EBC'|No|-|-|-
type|string|Type of Persistable Reference|The type identifier. 'LBC' for late-bound and 'EBC' for early-bound and 'CC' for compound CRSs.|Yes|Enumeration: EBC; LBC; CC|LBC|-
ver|string|Version|The engine version issuing the definition.|No|PE_10_3_1|-|-
vertEarlyBoundCRS|[earlyBoundCRS](#earlyBoundCRS)|Vertical early-bound CRS|The vertical CRS of the Compound CRS as early-bound CRS. Only present for 'type' == 'CC'. If 'vertEarlyBoundCRS' is non-null, 'vertLateBoundCRS' must be null.|No|-|-|-
vertLateBoundCRS|[lateBoundCRS](#lateBoundCRS)|Vertical late-bound CRS|The vertical CRS of the Compound CRS as late-bound CRS. Only present for 'type' == 'CC'. If 'vertLateBoundCRS' is non-null, 'vertEarlyBoundCRS' must be null.|No|-|-|-
wkt|string|Late-bound CRS WKT|Well-known text (Esri style) of the late-bound coordinate reference system. Only present for 'type' == 'LBC'|No|GEOGCS["GCS_WGS_1984",DATUM["D_WGS_1984 ,SPHEROID["WGS_1984",6378137.0,298.25722 3563]],PRIMEM["Greenwich",0.0],UNIT["Deg ree",0.0174532925199433],AUTHORITY["EPSG ",4326]]|-|-


### genericCT (Partial class)<a name="genericCT"></a>
**Generic CT**\
*Generic cartographic transformation.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
authCode|[authCode](#authCode)|Authority Code|The authority code for this item.|No|-|-|-
cts|array of [singleCT](#singleCT)|Transformation List |The ordered list of cartographic transformations. This property is only present for compound transforms 'CT'.|No|-|-|-
name|string|CT Name|The name of the generic cartographic transformation.|No|Fallback NAD27 to WGS 84 (79)/NAD27 to WGS 84 (33)|-|-
policy|string|Policy|The transformation policy - concatenated or fallback. This property is only present for compound transforms 'CT'.|No|Enumeration: Fallback; Concatenated|-|-
type|string|Type of Persistable Reference|The type identifier, 'ST' for single transformations 'CT' for compound transformations.|Yes|Enumeration: CT; ST|ST|-
ver|string|Version|The engine version issuing the definition.|No|PE_10_3_1|-|-
wkt|string|Well-known Text|The well-known text (Esri style) defining this transformation. This property is only present for single transforms 'ST'.|No|GEOGTRAN["ED_1950_To_WGS_1984_23",GEOGC ["GCS_European_1950",DATUM["D_European_1 950",SPHEROID["International_1924",63783 88.0,297.0]],PRIMEM["Greenwich",0.0],UNI T["Degree",0.0174532925199433]],GEOGCS[" GCS_WGS_1984",DATUM["D_WGS_1984",SPHEROI D["WGS_1984",6378137.0,298.257223563]],P RIMEM["Greenwich",0.0],UNIT["Degree",0.0 174532925199433]],METHOD["Position_Vecto r"],PARAMETER["X_Axis_Translation",-116. 641],PARAMETER["Y_Axis_Translation",-56. 931],PARAMETER["Z_Axis_Translation",-110 .559],PARAMETER["X_Axis_Rotation",0.893] ,PARAMETER["Y_Axis_Rotation",0.921],PARA METER["Z_Axis_Rotation",-0.917],PARAMETE R["Scale_Difference",-3.52],AUTHORITY["E PSG",1612]]|-|-


### lateBoundCRS (Partial class)<a name="lateBoundCRS"></a>
**Late-bound CRS**\
*Late-bound coordinate reference system, i.e. a CRS without a transformation binding to WGS 84.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
authCode|[authCode](#authCode)|Authority Code|The authority code for this item.|No|-|-|-
name|string|CRS Name|The name of the late-bound coordinate reference system.|Yes|GCS_WGS_1984|-|-
type|string|Type of Persistable Reference|The type identifier, fixed to 'LBC'.|Yes|Enumeration: LBC|LBC|-
ver|string|Version|The engine version issuing the definition.|No|PE_10_3_1|-|-
wkt|string|Late-bound CRS WKT|Well-known text (Esri style) of the late-bound coordinate reference system.|Yes|GEOGCS["GCS_WGS_1984",DATUM["D_WGS_1984 ,SPHEROID["WGS_1984",6378137.0,298.25722 3563]],PRIMEM["Greenwich",0.0],UNIT["Deg ree",0.0174532925199433],AUTHORITY["EPSG ",4326]]|-|-


### measurement (Partial class)<a name="measurement"></a>
**Measurement**\
*A measurement. It is a base measurement, also called dimension, if the 'ancestry' is 'root', a child measurement if the 'ancestry' contains more than one '.'-separated measurement names.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
ancestry|string|Measurement Ancestry|The ancestry of this measurement. Parent and child measurements are separated by a '.' symbol. An ancestry without a '.' is a base measurement or dimension.|Yes|Length; Energy.Torque.Torsional_Yield.Tube_Torsional_Yield|-|-
type|string|Type of Persistable Reference|The type identifier, fixed to 'UM'.|Yes|Enumeration: UM|UM|-


### scaleOffset (Partial class)<a name="scaleOffset"></a>
**Scale Offset**\
*Scale Offset parameter container.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
offset|number|offset|The offset; formula:  y = scale*(x-offset)|Yes|-459.67|-|-
scale|number|Scale Factor|The scale factor; formula:  y = scale*(x-offset)|Yes|0.5555555555555556|-|-


### singleCRS (Partial class)<a name="singleCRS"></a>
**Generic Single CRS**\
*Generic single coordinate reference system, either a late-bound or an early-bound CRS.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
authCode|[authCode](#authCode)|Authority Code|The authority code for this item.|No|-|-|-
compoundCT|[compoundCT](#compoundCT)|Compound Transformation|Compound transformation, which binds the late-bound CRS (lbCRS) to WGS 84. If absent, a single transformation (singleCT) must be present. Only present for 'type' == 'EBC'|No|-|-|-
lateBoundCRS|[lateBoundCRS](#lateBoundCRS)|Late-bound CRS|Late-bound CRS, which is bound to a single (singleCT) or compound (compoundCT) transformation to WGS 84. Only present for 'type' == 'EBC'.|No|-|-|-
name|string|CRS Name|The name of the generic coordinate reference system.|No|ED50 * EPSG-Nor N62 2001 / UTM zone 31N [23031,1612]|-|-
singleCT|[singleCT](#singleCT)|Single Transformation|Single Transformation, which binds the late-bound CRS (LbCRS) to WGS 84. If absent, a compound transformation (compoundCT) must be present. Only present for 'type' == 'EBC'|No|-|-|-
type|string|Type of Persistable Reference|The type identifier. 'LBC' for late-bound or 'EBC' for early-bound.|Yes|Enumeration: EBC; LBC; CC|LBC|-
ver|string|Version|The engine version issuing the definition.|No|PE_10_3_1|-|-
wkt|string|Late-bound CRS WKT|Well-known text (Esri style) of the late-bound coordinate reference system. Only present for 'type' == 'LBC'|No|GEOGCS["GCS_WGS_1984",DATUM["D_WGS_1984 ,SPHEROID["WGS_1984",6378137.0,298.25722 3563]],PRIMEM["Greenwich",0.0],UNIT["Deg ree",0.0174532925199433],AUTHORITY["EPSG ",4326]]|-|-


### singleCT (Partial class)<a name="singleCT"></a>
**Single CT**\
*Single cartographic transformation.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
authCode|[authCode](#authCode)|Authority Code|The authority code for this item.|No|-|-|-
name|string|Single CT Name|The name of the simple cartographic transformation.|Yes|ED_1950_UTM_Zone_31N|-|-
type|string|Type of Persistable Reference|The type identifier, fixed to 'ST'.|Yes|Enumeration: ST|ST|-
ver|string|Version|The engine version issuing the definition.|No|PE_10_3_1|-|-
wkt|string|Well-known Text|The well-known text (Esri style) defining this transformation.|Yes|GEOGTRAN["ED_1950_To_WGS_1984_23",GEOGC ["GCS_European_1950",DATUM["D_European_1 950",SPHEROID["International_1924",63783 88.0,297.0]],PRIMEM["Greenwich",0.0],UNI T["Degree",0.0174532925199433]],GEOGCS[" GCS_WGS_1984",DATUM["D_WGS_1984",SPHEROI D["WGS_1984",6378137.0,298.257223563]],P RIMEM["Greenwich",0.0],UNIT["Degree",0.0 174532925199433]],METHOD["Position_Vecto r"],PARAMETER["X_Axis_Translation",-116. 641],PARAMETER["Y_Axis_Translation",-56. 931],PARAMETER["Z_Axis_Translation",-110 .559],PARAMETER["X_Axis_Rotation",0.893] ,PARAMETER["Y_Axis_Rotation",0.921],PARA METER["Z_Axis_Rotation",-0.917],PARAMETE R["Scale_Difference",-3.52],AUTHORITY["E PSG",1612]]|-|-


### unit (Partial class)<a name="unit"></a>
**Generic Unit**\
*A unit of measure*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
abcd|[abcd](#abcd)|ABCD|ABCD parameter container.|No|-|-|-
baseMeasurement|[measurement](#measurement)|Base Measurement|The unit's base measurement.|Yes|-|-|-
scaleOffset|[scaleOffset](#scaleOffset)|Scale Offset|Scale Offset parameter container.|No|-|-|-
symbol|string|Unit Symbol|The unit symbol or short name.|Yes|degF|-|-
type|string|Type of Persistable Reference|The type identifier, either to 'USO' for scale/offset parameterization or 'UAD' for Energistics ABCD parameterization.|Yes|Enumeration: USO; UAD|USO|-


### unitABCD (Partial class)<a name="unitABCD"></a>
**Unit Energistics**\
*A unit of measure in Energistics ABCD parameterization.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
abcd|[abcd](#abcd)|ABCD|ABCD parameter container.|Yes|-|-|-
baseMeasurement|[measurement](#measurement)|Base Measurement|The unit's base measurement.|Yes|-|-|-
symbol|string|Unit Symbol|The unit symbol or short name.|Yes|degF|-|-
type|string|Type of Persistable Reference|The type identifier, fixed to 'UAD'.|Yes|Enumeration: UAD|UAD|-


### unitSO (Partial class)<a name="unitSO"></a>
**Unit Scale Offset**\
*A unit of measure, scale, offset parameterized.*

Property|Type|Title|Description|Req?|Enumeration or Examples|Default|Format
---|---|---|---|---|---|---|---
baseMeasurement|[measurement](#measurement)|Base Measurement|The unit's base measurement.|Yes|-|-|-
scaleOffset|[scaleOffset](#scaleOffset)|Scale Offset|Scale Offset parameter container.|Yes|-|-|-
symbol|string|Unit Symbol|The unit symbol or short name.|Yes|degF|-|-
type|string|Type of Persistable Reference|The type identifier, fixed to 'USO'.|Yes|Enumeration: USO|USO|-
