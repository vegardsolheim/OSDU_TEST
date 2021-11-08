[[_TOC_]]

#  Standalone Reference Points

## Goals
We want to be able to:
* Define a re-usable reference point, either vertical (1D) or in 3D, 
  e.g. a well template reference position.
  * re-usable means by simple relational reference from any other entity type; 
    e.g. `work-product-component--WellboreMarkerSet` &rarr; `master-data--ReferencePoint` 
  * e.g. a Seismic Reference Datum SRD
    
* Define a chained reference point, which relates to another reference point or 
  chained reference point. 
  * For 1D this is a vertical offset (depth or height)
  * For 3D this is a horizontal and a vertical offset.
    
* Master-data and work-product-component data should be able to relate to 
  reference points and/or chained vertical reference points.
  
## 1D (Vertical) ReferencePoint

Critical properties:

1. Vertical Coordinate Reference System (reference by ID).
1. Elevation (=Height) from the reference surface defined by the vertical CRS. 

Example record [here](master-data/reference-point/ReferencePoint_Vertical.json#L44)

![VerticalReferencePoint.png](_illustrations/VerticalReferencePoint.png)

## 3D ReferencePoint

Critical property

1. `AbstractSpatialLocation` carrying a single `AnyCrsPoint` in `AsIngestedCoordinates`
   with **embedded** (local) coordinate reference system. Optionally it can carry a copy
   of the point in `Wgs84Coordinates` for global discovery and representation.
   
Example record [here with CRS](master-data/reference-point/ReferencePoint_3Dpoint.json#L37) and 
[3D point in local CRS](master-data/reference-point/ReferencePoint_3Dpoint.json#L47) and 
[in WGS84](master-data/reference-point/ReferencePoint_3Dpoint.json#L64).
   
![3DReferencePoint.png](_illustrations/3DReferencePoint.png)

## 1D (Vertical) ChainedReferencePoint

Critical properties:
1. `Point.ReferencePointID` &rarr; `ReferencePoint` or `ChainedReferencePoint`. The yellow area 
   represents the ReferencePoint, to which this instance 'chains' to. It can also
   refer to a 3D variant, then the ChainedReferencePoint of type creates a reference 
   surface `Point.OffsetHeight` above the 3D point.
   
1. `Point.OffsetHeight` is the relative height above the reference this point is chained to.

Example record [here (ReferencePointID)](master-data/reference-point/ChainedReferencePoint_Vertical.json#L47) and
[here (OffsetHeight)](master-data/reference-point/ChainedReferencePoint_Vertical.json#L48)

![ChainedReferencePoint.png](_illustrations/ChainedReferencePointVertical.png)

## 3D ChainedReferencePoint

Critical properties:
1. `Point.ReferencePointID` &rarr; `ReferencePoint` or `ChainedReferencePoint`. The yellow area 
   represents the ReferencePoint, to which this instance 'chains' to. 
1. `point.OffsetX` the X-offset relative to the `ReferencePointID` in the CRS context of that reference.
1. `point.OffsetY` the Y-offset relative to the `ReferencePointID` in the CRS context of that reference.
1. `point.OffsetZ` the Z-offset relative to the `ReferencePointID` in the CRS context of that reference.

Example record [here (ReferencePointID)](master-data/reference-point/ChainedReferencePoint_3DOffset.json#L37) and 
[offsets here](master-data/reference-point/ChainedReferencePoint_3DOffset.json#L38)

![ChainedReferencePoint3D.png](_illustrations/ChainedReferencePoint3D.png)

# Usage Examples
## Wellbore 
### Using Vertical ReferencePoint

Example record [here, using the ReferencePoint](master-data/Wellbore.1.1.0_Vertical.json#L102)
relating to [a ChainedReferencePoint instance](master-data/reference-point/ChainedReferencePoint_Vertical.json).

### Using 3D ReferencePoint

Example record [here, using the ReferencePoint](master-data/Wellbore.1.1.0_3DOffset.json#L112)
relating to [a ChainedReferencePoint (3D) instance](master-data/reference-point/ChainedReferencePoint_3DOffset.json).

## WellboreMarkerSet

### Using Vertical ReferencePoint

Example record [here, using ReferencePoint](work-product-component/WellboreMarkerSet.Vertical.json#L176), 
relating to [a ChainedReferencePoint instance](master-data/reference-point/ChainedReferencePoint_Vertical.json).

## Standalone Seismic Reference Datum (SRD)

Example record [here, using ReferencePoint](master-data/reference-point/SRD.json#L52), 

