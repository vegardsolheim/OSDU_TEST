# AbstractSpatialLocation
A geographic object which can be described by a set of points.
 
Cumulative Name|Parent Type|Value Type|Required?|Title|Description|Pattern|Format|Example
-----|-----|-----|-----|-----|-----|-----|-----|-----
SpatialLocationCoordinatesDate| |string|optional|Spatial Location Coordinates Date|Date when coordinates were measured or retrieved.|(No pattern)|date-time|(No example)
QuantitativeAccuracyBandID referring to [QuantitativeAccuracyBand](QuantitativeAccuracyBand.md)| |string|optional|Quantitative Accuracy Band Id|An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.|^srn:&lt;namespace&gt;:reference-data\/QuantitativeAccuracyBand:[^:]+:[0-9]*$|(No format)|(No example)
QualitativeSpatialAccuracyTypeID referring to [QualitativeSpatialAccuracyType](QualitativeSpatialAccuracyType.md)| |string|optional|Qualitative Spatial Accuracy Type Id|A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.|^srn:&lt;namespace&gt;:reference-data\/QualitativeSpatialAccuracyType:[^:]+:[0-9]*$|(No format)|(No example)
CoordinateQualityCheckPerformedBy| |string|optional|Coordinate Quality Check Performed By|The user who performed the Quality Check.|(No pattern)|(No format)|(No example)
CoordinateQualityCheckDateTime| |string|optional|Coordinate Quality Check Date Time|The date of the Quality Check.|(No pattern)|date-time|(No example)
CoordinateQualityCheckRemark| |string|optional|Coordinate Quality Check Remark|Freetext remark on Quality Check.|(No pattern)|(No format)|(No example)
Coordinates[].x|[AbstractCoordinates](AbstractCoordinates.md)|number|optional|X|x is Easting or Longitude.|(No pattern)|(No format)|(No example)
Coordinates[].y|[AbstractCoordinates](AbstractCoordinates.md)|number|optional|Y|y is Northing or Latitude.|(No pattern)|(No format)|(No example)
SpatialParameterTypeID referring to [SpatialParameterType](SpatialParameterType.md)| |string|optional|Spatial Parameter Type Id|A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).|^srn:&lt;namespace&gt;:reference-data\/SpatialParameterType:[^:]+:[0-9]*$|(No format)|(No example)
SpatialGeometryTypeID referring to [SpatialGeometryType](SpatialGeometryType.md)| |string|optional|Spatial Geometry Type Id|Indicates the expected look of the SPATIAL_PARAMETER_TYPE, e.g. a point, a line, a polyline (e.g. coastline, made up of vertexes), an area, a volume. E.g. a Well Surface is a point (an identifiable feature in its own right), a coastline could be a polyline.|^srn:&lt;namespace&gt;:reference-data\/SpatialGeometryType:[^:]+:[0-9]*$|(No format)|(No example)
VerticalCRSID referring to [VerticalCRS](VerticalCRS.md)| |string|optional|Vertical Crsid|Vertical CRS.|^srn:&lt;namespace&gt;:reference-data\/VerticalCRS:[^:]+:[0-9]*$|(No format)|(No example)
HorizontalCRSID referring to [HorizontalCRS](HorizontalCRS.md)| |string|optional|Horizontal Crsid|Horizontal CRS.|^srn:&lt;namespace&gt;:reference-data\/HorizontalCRS:[^:]+:[0-9]*$|(No format)|(No example)
Elevation| |number|optional|Elevation|The elevation of the measured coordinates above the datum expressed by the VerticalCRS.|(No pattern)|(No format)|(No example)
HeightAboveGroundLevel| |number|optional|Height Above Ground Level|The height of the measured coordinates above the ground.|(No pattern)|(No format)|(No example)
HeightAboveGroundLevelUOMID referring to [UnitOfMeasure](UnitOfMeasure.md)| |string|optional|Height Above Ground Level Uomid|Unit of Measure for the height above ground level.|^srn:&lt;namespace&gt;:reference-data\/UnitOfMeasure:[^:]+:[0-9]*$|(No format)|(No example)
 
[Back to Overview README](../README.md)
 
 
# E-R Diagram AbstractSpatialLocation
 
![AbstractSpatialLocation](AbstractSpatialLocation.png)
 
 
[Back to Overview README](../README.md)
 