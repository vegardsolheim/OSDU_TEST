# This code parses date/times, so please
#
#     pip install python-dateutil
#
# To use this code, make sure you
#
#     import json
#
# and then, to convert JSON from a string, do
#
#     result = coordinate_reference_system_from_dict(json.loads(json_string))

from dataclasses import dataclass
from typing import Optional, Any, List, Dict, TypeVar, Type, cast, Callable
from enum import Enum
from datetime import datetime
import dateutil.parser


T = TypeVar("T")
EnumT = TypeVar("EnumT", bound=Enum)


def from_str(x: Any) -> str:
    assert isinstance(x, str)
    return x


def from_none(x: Any) -> Any:
    assert x is None
    return x


def from_union(fs, x):
    for f in fs:
        try:
            return f(x)
        except:
            pass
    assert False


def from_int(x: Any) -> int:
    assert isinstance(x, int) and not isinstance(x, bool)
    return x


def to_class(c: Type[T], x: Any) -> dict:
    assert isinstance(x, c)
    return cast(Any, x).to_dict()


def from_datetime(x: Any) -> datetime:
    return dateutil.parser.parse(x)


def from_float(x: Any) -> float:
    assert isinstance(x, (float, int)) and not isinstance(x, bool)
    return float(x)


def to_float(x: Any) -> float:
    assert isinstance(x, (int, float))
    return x


def from_bool(x: Any) -> bool:
    assert isinstance(x, bool)
    return x


def from_list(f: Callable[[Any], T], x: Any) -> List[T]:
    assert isinstance(x, list)
    return [f(y) for y in x]


def from_dict(f: Callable[[Any], T], x: Any) -> Dict[str, T]:
    assert isinstance(x, dict)
    return { k: f(v) for (k, v) in x.items() }


def to_enum(c: Type[EnumT], x: Any) -> EnumT:
    assert isinstance(x, c)
    return x.value


@dataclass
class BaseCRSAuthorityCode:
    """The BaseCRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'BaseCRSAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return BaseCRSAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class BaseCRS:
    """The base geographic CRS of this projected CRS. Only populated for
    CoordinateReferenceSystemType==ProjectedCRS.
    """
    """The BaseCRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[BaseCRSAuthorityCode] = None
    """The relationship to the BaseCRS."""
    base_crsid: Optional[str] = None
    """The name of the base CRS."""
    name: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'BaseCRS':
        assert isinstance(obj, dict)
        authority_code = from_union([BaseCRSAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        base_crsid = from_union([from_str, from_none], obj.get("BaseCRSID"))
        name = from_union([from_str, from_none], obj.get("Name"))
        return BaseCRS(authority_code, base_crsid, name)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(BaseCRSAuthorityCode, x), from_none], self.authority_code)
        result["BaseCRSID"] = from_union([from_str, from_none], self.base_crsid)
        result["Name"] = from_union([from_str, from_none], self.name)
        return result


class CRSType(Enum):
    """The type of coordinate reference system. This is an enumeration of concrete sub-types."""
    BOUND_CRS = "BoundCRS"
    COMPOUND_CRS = "CompoundCRS"
    DERIVED_CRS = "DerivedCRS"
    ENGINEERING_CRS = "EngineeringCRS"
    GEODETIC_CRS = "GeodeticCRS"
    PROJECTED_CRS = "ProjectedCRS"
    VERTICAL_CRS = "VerticalCRS"


@dataclass
class CoordinateSystemAuthorityCode:
    """The CoordinateSystem authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'CoordinateSystemAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return CoordinateSystemAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class CoordinateSystem:
    """The coordinate system defining the dimension and individual axes used by the CRS."""
    """The CoordinateSystem authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[CoordinateSystemAuthorityCode] = None
    """The horizontal unit for 2-dimensional or 3-dimensional coordinate systems. This property
    is not populated for 1-dimensional coordinate systems (Vertical CRSs).
    """
    horizontal_axis_unit_id: Optional[str] = None
    """The name of the Coordinate System."""
    name: Optional[str] = None
    """The vertical unit for 1-dimensional or 3-dimensional coordinate systems."""
    vertical_axis_unit_id: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'CoordinateSystem':
        assert isinstance(obj, dict)
        authority_code = from_union([CoordinateSystemAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        horizontal_axis_unit_id = from_union([from_str, from_none], obj.get("HorizontalAxisUnitID"))
        name = from_union([from_str, from_none], obj.get("Name"))
        vertical_axis_unit_id = from_union([from_str, from_none], obj.get("VerticalAxisUnitID"))
        return CoordinateSystem(authority_code, horizontal_axis_unit_id, name, vertical_axis_unit_id)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(CoordinateSystemAuthorityCode, x), from_none], self.authority_code)
        result["Name"] = from_union([from_str, from_none], self.name)
        result["HorizontalAxisUnitID"] = from_union([from_str, from_none], self.horizontal_axis_unit_id)
        result["VerticalAxisUnitID"] = from_union([from_str, from_none], self.vertical_axis_unit_id)
        return result


@dataclass
class DatumAuthorityCode:
    """The Datum authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'DatumAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return DatumAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class Datum:
    """The datum of this CRS. Only populated for CoordinateReferenceSystemType in
    [GeographicCRS, VerticalCRS, EngineeringCRS].
    """
    """The Datum authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[DatumAuthorityCode] = None
    """The name of the Datum."""
    name: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'Datum':
        assert isinstance(obj, dict)
        authority_code = from_union([DatumAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        name = from_union([from_str, from_none], obj.get("Name"))
        return Datum(authority_code, name)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(DatumAuthorityCode, x), from_none], self.authority_code)
        result["Name"] = from_union([from_str, from_none], self.name)
        return result


@dataclass
class DatumEnsembleAuthorityCode:
    """The DatumEnsemble authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'DatumEnsembleAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return DatumEnsembleAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class DatumEnsemble:
    """The DatumEnsemble for the CRS's datum. Only populated for GeographicCRS."""
    """The DatumEnsemble authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[DatumEnsembleAuthorityCode] = None
    """The name of the DatumEnsemble."""
    name: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'DatumEnsemble':
        assert isinstance(obj, dict)
        authority_code = from_union([DatumEnsembleAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        name = from_union([from_str, from_none], obj.get("Name"))
        return DatumEnsemble(authority_code, name)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(DatumEnsembleAuthorityCode, x), from_none], self.authority_code)
        result["Name"] = from_union([from_str, from_none], self.name)
        return result


@dataclass
class HorizontalCRSAuthorityCode:
    """The HorizontalCRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'HorizontalCRSAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return HorizontalCRSAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class HorizontalCRS:
    """The horizontal CRS reference of a CompoundCRS. Only populated for
    CoordinateReferenceSystemType==CompoundCRS.
    """
    """The HorizontalCRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[HorizontalCRSAuthorityCode] = None
    """The relationship to the HorizontalCrs."""
    horizontal_crsid: Optional[str] = None
    """The name of the HorizontalCrs."""
    name: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'HorizontalCRS':
        assert isinstance(obj, dict)
        authority_code = from_union([HorizontalCRSAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        horizontal_crsid = from_union([from_str, from_none], obj.get("HorizontalCRSID"))
        name = from_union([from_str, from_none], obj.get("Name"))
        return HorizontalCRS(authority_code, horizontal_crsid, name)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(HorizontalCRSAuthorityCode, x), from_none], self.authority_code)
        result["HorizontalCRSID"] = from_union([from_str, from_none], self.horizontal_crsid)
        result["Name"] = from_union([from_str, from_none], self.name)
        return result


@dataclass
class AbstractAliasNames:
    """A list of alternative names for an object.  The preferred name is in a separate, scalar
    property.  It may or may not be repeated in the alias list, though a best practice is to
    include it if the list is present, but to omit the list if there are no other names.
    Note that the abstract entity is an array so the $ref to it is a simple property
    reference.
    """
    """Alternative Name value of defined name type for an object."""
    alias_name: Optional[str] = None
    """The naming system or authority that defined this alias name."""
    alias_name_type_id: Optional[str] = None
    """The StandardsOrganisation (reference-data) or Organisation (master-data) that provided
    the name (the source).
    """
    definition_organisation_id: Optional[str] = None
    """The date and time when an alias name becomes effective."""
    effective_date_time: Optional[datetime] = None
    """The data and time when an alias name is no longer in effect."""
    termination_date_time: Optional[datetime] = None

    @staticmethod
    def from_dict(obj: Any) -> 'AbstractAliasNames':
        assert isinstance(obj, dict)
        alias_name = from_union([from_str, from_none], obj.get("AliasName"))
        alias_name_type_id = from_union([from_str, from_none], obj.get("AliasNameTypeID"))
        definition_organisation_id = from_union([from_str, from_none], obj.get("DefinitionOrganisationID"))
        effective_date_time = from_union([from_datetime, from_none], obj.get("EffectiveDateTime"))
        termination_date_time = from_union([from_datetime, from_none], obj.get("TerminationDateTime"))
        return AbstractAliasNames(alias_name, alias_name_type_id, definition_organisation_id, effective_date_time, termination_date_time)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AliasName"] = from_union([from_str, from_none], self.alias_name)
        result["AliasNameTypeID"] = from_union([from_str, from_none], self.alias_name_type_id)
        result["DefinitionOrganisationID"] = from_union([from_str, from_none], self.definition_organisation_id)
        result["EffectiveDateTime"] = from_union([lambda x: x.isoformat(), from_none], self.effective_date_time)
        result["TerminationDateTime"] = from_union([lambda x: x.isoformat(), from_none], self.termination_date_time)
        return result


@dataclass
class PreferredUsageAuthorityCode:
    """The PreferredUsage authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'PreferredUsageAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return PreferredUsageAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class PreferredExtentAuthorityCode:
    """The Preferred Extent authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'PreferredExtentAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return PreferredExtentAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class PreferredExtent:
    """Extent or area of use information."""
    """The Preferred Extent authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[PreferredExtentAuthorityCode] = None
    """Eastern longitude limit of the bounding box in degrees based on WGS 84"""
    bounding_box_east_bound_longitude: Optional[float] = None
    """Northern latitude limit of the bounding box in degrees based on WGS 84"""
    bounding_box_north_bound_latitude: Optional[float] = None
    """Southern latitude limit of the bounding box in degrees based on WGS 84"""
    bounding_box_south_bound_latitude: Optional[float] = None
    """Western longitude limit of the bounding box in degrees based on WGS 84"""
    bounding_box_west_bound_longitude: Optional[float] = None
    """The description of the Extent."""
    description: Optional[str] = None
    """The name of the Extent."""
    name: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'PreferredExtent':
        assert isinstance(obj, dict)
        authority_code = from_union([PreferredExtentAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        bounding_box_east_bound_longitude = from_union([from_float, from_none], obj.get("BoundingBoxEastBoundLongitude"))
        bounding_box_north_bound_latitude = from_union([from_float, from_none], obj.get("BoundingBoxNorthBoundLatitude"))
        bounding_box_south_bound_latitude = from_union([from_float, from_none], obj.get("BoundingBoxSouthBoundLatitude"))
        bounding_box_west_bound_longitude = from_union([from_float, from_none], obj.get("BoundingBoxWestBoundLongitude"))
        description = from_union([from_str, from_none], obj.get("Description"))
        name = from_union([from_str, from_none], obj.get("Name"))
        return PreferredExtent(authority_code, bounding_box_east_bound_longitude, bounding_box_north_bound_latitude, bounding_box_south_bound_latitude, bounding_box_west_bound_longitude, description, name)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(PreferredExtentAuthorityCode, x), from_none], self.authority_code)
        result["BoundingBoxEastBoundLongitude"] = from_union([to_float, from_none], self.bounding_box_east_bound_longitude)
        result["BoundingBoxNorthBoundLatitude"] = from_union([to_float, from_none], self.bounding_box_north_bound_latitude)
        result["BoundingBoxSouthBoundLatitude"] = from_union([to_float, from_none], self.bounding_box_south_bound_latitude)
        result["BoundingBoxWestBoundLongitude"] = from_union([to_float, from_none], self.bounding_box_west_bound_longitude)
        result["Description"] = from_union([from_str, from_none], self.description)
        result["Name"] = from_union([from_str, from_none], self.name)
        return result


@dataclass
class PreferredScopeAuthorityCode:
    """The Preferred Scope authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'PreferredScopeAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return PreferredScopeAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class PreferredScope:
    """Scope declaration."""
    """The Preferred Scope authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[PreferredScopeAuthorityCode] = None
    """The name of the Scope."""
    name: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'PreferredScope':
        assert isinstance(obj, dict)
        authority_code = from_union([PreferredScopeAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        name = from_union([from_str, from_none], obj.get("Name"))
        return PreferredScope(authority_code, name)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(PreferredScopeAuthorityCode, x), from_none], self.authority_code)
        result["Name"] = from_union([from_str, from_none], self.name)
        return result


@dataclass
class PreferredUsage:
    """Scope and extent information about the described CRS."""
    """The PreferredUsage authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[PreferredUsageAuthorityCode] = None
    """Extent or area of use information."""
    extent: Optional[PreferredExtent] = None
    """The name of the Usage."""
    name: Optional[str] = None
    """Scope declaration."""
    scope: Optional[PreferredScope] = None

    @staticmethod
    def from_dict(obj: Any) -> 'PreferredUsage':
        assert isinstance(obj, dict)
        authority_code = from_union([PreferredUsageAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        extent = from_union([PreferredExtent.from_dict, from_none], obj.get("Extent"))
        name = from_union([from_str, from_none], obj.get("Name"))
        scope = from_union([PreferredScope.from_dict, from_none], obj.get("Scope"))
        return PreferredUsage(authority_code, extent, name, scope)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(PreferredUsageAuthorityCode, x), from_none], self.authority_code)
        result["Extent"] = from_union([lambda x: to_class(PreferredExtent, x), from_none], self.extent)
        result["Name"] = from_union([from_str, from_none], self.name)
        result["Scope"] = from_union([lambda x: to_class(PreferredScope, x), from_none], self.scope)
        return result


@dataclass
class ProjectionOperationAuthorityCode:
    """The Projection Operation authority code, corresponding to the ISO19111 ID and 'projjson'
    id.
    """
    """The projection operation  authority governing the 'Code'."""
    authority: Optional[str] = None
    """The projection operation code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'ProjectionOperationAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return ProjectionOperationAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class Projection:
    """The projection operation of a ProjectedCRS. Only populated for
    CoordinateReferenceSystemType==ProjectedCRS.
    """
    """The Projection Operation authority code, corresponding to the ISO19111 ID and 'projjson'
    id.
    """
    authority_code: Optional[ProjectionOperationAuthorityCode] = None
    """The name of the projection."""
    name: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'Projection':
        assert isinstance(obj, dict)
        authority_code = from_union([ProjectionOperationAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        name = from_union([from_str, from_none], obj.get("Name"))
        return Projection(authority_code, name)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(ProjectionOperationAuthorityCode, x), from_none], self.authority_code)
        result["Name"] = from_union([from_str, from_none], self.name)
        return result


@dataclass
class SourceCRSAuthorityCode:
    """The SourceCRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'SourceCRSAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return SourceCRSAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class SourceCRS:
    """The source CRS of a BoundCRS. Only populated for CoordinateReferenceSystemType==BoundCRS."""
    """The SourceCRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[SourceCRSAuthorityCode] = None
    """The name of the Source CRS."""
    name: Optional[str] = None
    """The relationship to the source CoordinateRefSystem."""
    source_crsid: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'SourceCRS':
        assert isinstance(obj, dict)
        authority_code = from_union([SourceCRSAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        name = from_union([from_str, from_none], obj.get("Name"))
        source_crsid = from_union([from_str, from_none], obj.get("SourceCRSID"))
        return SourceCRS(authority_code, name, source_crsid)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(SourceCRSAuthorityCode, x), from_none], self.authority_code)
        result["Name"] = from_union([from_str, from_none], self.name)
        result["SourceCRSID"] = from_union([from_str, from_none], self.source_crsid)
        return result


@dataclass
class TargetCRSAuthorityCode:
    """The TargetCRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'TargetCRSAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return TargetCRSAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class TargetCRS:
    """The target CRS of this bound CRS. Only populated for
    CoordinateReferenceSystemType==BoundCRS.
    """
    """The TargetCRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[TargetCRSAuthorityCode] = None
    """The name of the base CRS."""
    name: Optional[str] = None
    """The relationship to the TargetCRS."""
    target_crsid: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'TargetCRS':
        assert isinstance(obj, dict)
        authority_code = from_union([TargetCRSAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        name = from_union([from_str, from_none], obj.get("Name"))
        target_crsid = from_union([from_str, from_none], obj.get("TargetCRSID"))
        return TargetCRS(authority_code, name, target_crsid)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(TargetCRSAuthorityCode, x), from_none], self.authority_code)
        result["Name"] = from_union([from_str, from_none], self.name)
        result["TargetCRSID"] = from_union([from_str, from_none], self.target_crsid)
        return result


@dataclass
class TransformationAuthorityCode:
    """The Transformation authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'TransformationAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return TransformationAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class BoundTransformation:
    """The Transformation bound to the BaseCRS in a BoundCRS. Only populated for
    CoordinateReferenceSystemType==BoundCRS.
    """
    """The Transformation authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[TransformationAuthorityCode] = None
    """The name of the Transformation."""
    name: Optional[str] = None
    """The relationship to the bound transformation."""
    transformation_id: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'BoundTransformation':
        assert isinstance(obj, dict)
        authority_code = from_union([TransformationAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        name = from_union([from_str, from_none], obj.get("Name"))
        transformation_id = from_union([from_str, from_none], obj.get("TransformationID"))
        return BoundTransformation(authority_code, name, transformation_id)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(TransformationAuthorityCode, x), from_none], self.authority_code)
        result["Name"] = from_union([from_str, from_none], self.name)
        result["TransformationID"] = from_union([from_str, from_none], self.transformation_id)
        return result


@dataclass
class UsageAuthorityCode:
    """The Usage authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'UsageAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return UsageAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class ExtentAuthorityCode:
    """The Extent authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'ExtentAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return ExtentAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class Extent:
    """Extent or area of use information."""
    """The Extent authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[ExtentAuthorityCode] = None
    """Eastern longitude limit of the bounding box in degrees based on WGS 84"""
    bounding_box_east_bound_longitude: Optional[float] = None
    """Northern latitude limit of the bounding box in degrees based on WGS 84"""
    bounding_box_north_bound_latitude: Optional[float] = None
    """Southern latitude limit of the bounding box in degrees based on WGS 84"""
    bounding_box_south_bound_latitude: Optional[float] = None
    """Western longitude limit of the bounding box in degrees based on WGS 84"""
    bounding_box_west_bound_longitude: Optional[float] = None
    """The description of the Extent."""
    description: Optional[str] = None
    """The name of the Extent."""
    name: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'Extent':
        assert isinstance(obj, dict)
        authority_code = from_union([ExtentAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        bounding_box_east_bound_longitude = from_union([from_float, from_none], obj.get("BoundingBoxEastBoundLongitude"))
        bounding_box_north_bound_latitude = from_union([from_float, from_none], obj.get("BoundingBoxNorthBoundLatitude"))
        bounding_box_south_bound_latitude = from_union([from_float, from_none], obj.get("BoundingBoxSouthBoundLatitude"))
        bounding_box_west_bound_longitude = from_union([from_float, from_none], obj.get("BoundingBoxWestBoundLongitude"))
        description = from_union([from_str, from_none], obj.get("Description"))
        name = from_union([from_str, from_none], obj.get("Name"))
        return Extent(authority_code, bounding_box_east_bound_longitude, bounding_box_north_bound_latitude, bounding_box_south_bound_latitude, bounding_box_west_bound_longitude, description, name)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(ExtentAuthorityCode, x), from_none], self.authority_code)
        result["BoundingBoxEastBoundLongitude"] = from_union([to_float, from_none], self.bounding_box_east_bound_longitude)
        result["BoundingBoxNorthBoundLatitude"] = from_union([to_float, from_none], self.bounding_box_north_bound_latitude)
        result["BoundingBoxSouthBoundLatitude"] = from_union([to_float, from_none], self.bounding_box_south_bound_latitude)
        result["BoundingBoxWestBoundLongitude"] = from_union([to_float, from_none], self.bounding_box_west_bound_longitude)
        result["Description"] = from_union([from_str, from_none], self.description)
        result["Name"] = from_union([from_str, from_none], self.name)
        return result


@dataclass
class ScopeAuthorityCode:
    """The Scope authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'ScopeAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return ScopeAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class Scope:
    """Scope declaration."""
    """The Scope authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[ScopeAuthorityCode] = None
    """The name of the Scope."""
    name: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'Scope':
        assert isinstance(obj, dict)
        authority_code = from_union([ScopeAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        name = from_union([from_str, from_none], obj.get("Name"))
        return Scope(authority_code, name)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(ScopeAuthorityCode, x), from_none], self.authority_code)
        result["Name"] = from_union([from_str, from_none], self.name)
        return result


@dataclass
class Usage:
    """Scope and extent information about the described CRS."""
    """The Usage authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[UsageAuthorityCode] = None
    """Extent or area of use information."""
    extent: Optional[Extent] = None
    """The name of the Usage."""
    name: Optional[str] = None
    """Scope declaration."""
    scope: Optional[Scope] = None

    @staticmethod
    def from_dict(obj: Any) -> 'Usage':
        assert isinstance(obj, dict)
        authority_code = from_union([UsageAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        extent = from_union([Extent.from_dict, from_none], obj.get("Extent"))
        name = from_union([from_str, from_none], obj.get("Name"))
        scope = from_union([Scope.from_dict, from_none], obj.get("Scope"))
        return Usage(authority_code, extent, name, scope)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(UsageAuthorityCode, x), from_none], self.authority_code)
        result["Extent"] = from_union([lambda x: to_class(Extent, x), from_none], self.extent)
        result["Name"] = from_union([from_str, from_none], self.name)
        result["Scope"] = from_union([lambda x: to_class(Scope, x), from_none], self.scope)
        return result


@dataclass
class VerticalCRSAuthorityCode:
    """The VerticalCRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """The code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'VerticalCRSAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return VerticalCRSAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class VerticalCRS:
    """The vertical CRS reference of a CompoundCRS. Only populated for
    CoordinateReferenceSystemType==CompoundCRS.
    """
    """The VerticalCRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[VerticalCRSAuthorityCode] = None
    """The name of the VerticalCrs."""
    name: Optional[str] = None
    """The relationship to the VerticalCrs."""
    vertical_crsid: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'VerticalCRS':
        assert isinstance(obj, dict)
        authority_code = from_union([VerticalCRSAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        name = from_union([from_str, from_none], obj.get("Name"))
        vertical_crsid = from_union([from_str, from_none], obj.get("VerticalCRSID"))
        return VerticalCRS(authority_code, name, vertical_crsid)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(VerticalCRSAuthorityCode, x), from_none], self.authority_code)
        result["Name"] = from_union([from_str, from_none], self.name)
        result["VerticalCRSID"] = from_union([from_str, from_none], self.vertical_crsid)
        return result


@dataclass
class CoordinateReferenceSystem:
    """Used to describe any kind of coordinate reference system. The type is identified by
    CoordinateReferenceSystemType (used by the system) and Kind facing the end-user. The Code
    is according to OSDU standard a string, the EPSG standard number is available via the
    CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority carries
    EPSG's DataSource. AliasNames carry the EPSG Alias contents.
    """
    """Name of the authority, or organisation, which governs the entity value and from which it
    is sourced.
    """
    attribution_authority: Optional[str] = None
    """Name, URL, or other identifier of the publication, or repository, of the attribution
    source organisation from which the entity value is sourced.
    """
    attribution_publication: Optional[str] = None
    """The distinct instance of the attribution publication, by version number, sequence number,
    date of publication, etc., that was used for the entity value.
    """
    attribution_revision: Optional[str] = None
    """The base geographic CRS of this projected CRS. Only populated for
    CoordinateReferenceSystemType==ProjectedCRS.
    """
    base_crs: Optional[BaseCRS] = None
    """The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR."""
    code: Optional[str] = None
    """The code as number as opposed to the Code defined as a string."""
    code_as_number: Optional[int] = None
    """The namespace or authority name governing this CRS definition, e.g. EPSG for contents
    from the EPSG Geodetic Parameter Dataset.
    """
    code_space: Optional[str] = None
    """For reference values published and governed by OSDU: The date and time the record was
    committed into the OSDU member GitLab reference-values repository. The sole purpose of
    this date is to optimise the OSDU milestone upgrades. It allows the upgrade code to
    figure out whether or not the record must be PUT into reference value storage.
    """
    commit_date: Optional[datetime] = None
    """The type of coordinate reference system. This is an enumeration of concrete sub-types."""
    coordinate_reference_system_type: Optional[CRSType] = None
    """The coordinate system defining the dimension and individual axes used by the CRS."""
    coordinate_system: Optional[CoordinateSystem] = None
    """The datum of a this CRS. Only populated for CoordinateReferenceSystemType in
    [GeographicCRS, VerticalCRS, EngineeringCRS].
    """
    datum: Optional[Datum] = None
    """The DatumEnsemble for the CRS's datum. Only populated for GeographicCRS."""
    datum_ensemble: Optional[DatumEnsemble] = None
    """The text which describes a NAME TYPE in detail."""
    description: Optional[str] = None
    """The horizontal CRS reference of a CompoundCRS. Only populated for
    CoordinateReferenceSystemType==CompoundCRS.
    """
    horizontal_crs: Optional[HorizontalCRS] = None
    """Native identifier from a Master Data Management System or other trusted source external
    to OSDU - stored here in order to allow for multi-system connection and synchronization.
    If used, the "Source" property should identify that source system.
    """
    id: Optional[str] = None
    """By default reference values are considered as 'active'. An absent 'InactiveIndicator'
    property value means the reference value is in active use. When 'InactiveIndicator' is
    set true the reverence value is no longer in use and should no longer be offered as a
    choice.
    """
    inactive_indicator: Optional[bool] = None
    """The InformationSource providing the CRS definition if different from AttributionAuthority."""
    information_source: Optional[str] = None
    """The kind of CRS, e.g. bound, compound, derived, engineering, geocentric, geographic 2D,
    geographic 3D, projected, vertical.
    """
    kind: Optional[str] = None
    """The name of the entity instance."""
    name: Optional[str] = None
    """Alternative names, including historical, by which this entity instance is/has been known."""
    name_alias: Optional[List[AbstractAliasNames]] = None
    """Used for export and actionable instructions to a conversion/transformation engine. It is
    initially based on Esri well-known text (WKT). Eventually, when Esri WKT are convertible
    into ISO WKT and vice versa, the definition can be replaced by
    https://proj.org/schemas/v0.2/projjson.schema.json.
    """
    persistable_reference: Optional[str] = None
    """Raw OGC WKT2 definition."""
    ogc_well_known_text2: Optional[str] = None
    """Scope and extent information about the described CRS."""
    preferred_usage: Optional[PreferredUsage] = None
    """The projection operation of a ProjectedCRS. Only populated for
    CoordinateReferenceSystemType==ProjectedCRS.
    """
    projection: Optional[Projection] = None
    """The revision date of this CRS."""
    revision_date: Optional[datetime] = None
    """The source CRS of a BoundCRS. Only populated for CoordinateReferenceSystemType==BoundCRS."""
    source_crs: Optional[SourceCRS] = None
    """The target CRS of this bound CRS. Only populated for
    CoordinateReferenceSystemType==BoundCRS.
    """
    target_crs: Optional[TargetCRS] = None
    """The Transformation bound to the BaseCRS in a BoundCRS. Only populated for
    CoordinateReferenceSystemType==BoundCRS.
    """
    transformation: Optional[BoundTransformation] = None
    """Contextual information about scope and extent/area of use."""
    usages: Optional[List[Usage]] = None
    """The vertical CRS reference of a CompoundCRS. Only populated for
    CoordinateReferenceSystemType==CompoundCRS.
    """
    vertical_crs: Optional[VerticalCRS] = None
    """The 2-dimensional bounding box derived from the extent (Polygon or MultiPolygon) based on
    WGS 84 (EPSG:4326). The schema of this substructure is identical to the GeoJSON
    FeatureCollection https://geojson.org/schema/FeatureCollection.json. The coordinate
    sequence follows GeoJSON standard, i.e. longitude, latitude. CoordinateReferenceSystems with 
    an extent crossing the anti-meridian are represented by a MultiPolygon.
    """
    wgs84_coordinates: Optional[Dict[str, Any]] = None

    @staticmethod
    def from_dict(obj: Any) -> 'CoordinateReferenceSystem':
        assert isinstance(obj, dict)
        attribution_authority = from_union([from_str, from_none], obj.get("AttributionAuthority"))
        attribution_publication = from_union([from_str, from_none], obj.get("AttributionPublication"))
        attribution_revision = from_union([from_str, from_none], obj.get("AttributionRevision"))
        base_crs = from_union([BaseCRS.from_dict, from_none], obj.get("BaseCRS"))
        code = from_union([from_str, from_none], obj.get("Code"))
        code_as_number = from_union([from_int, from_none], obj.get("CodeAsNumber"))
        code_space = from_union([from_str, from_none], obj.get("CodeSpace"))
        commit_date = from_union([from_datetime, from_none], obj.get("CommitDate"))
        coordinate_reference_system_type = from_union([CRSType, from_none], obj.get("CoordinateReferenceSystemType"))
        coordinate_system = from_union([CoordinateSystem.from_dict, from_none], obj.get("CoordinateSystem"))
        datum = from_union([Datum.from_dict, from_none], obj.get("Datum"))
        datum_ensemble = from_union([DatumEnsemble.from_dict, from_none], obj.get("DatumEnsemble"))
        description = from_union([from_str, from_none], obj.get("Description"))
        horizontal_crs = from_union([HorizontalCRS.from_dict, from_none], obj.get("HorizontalCRS"))
        o_id = from_union([from_str, from_none], obj.get("ID"))
        inactive_indicator = from_union([from_bool, from_none], obj.get("InactiveIndicator"))
        information_source = from_union([from_str, from_none], obj.get("InformationSource"))
        kind = from_union([from_str, from_none], obj.get("Kind"))
        name = from_union([from_str, from_none], obj.get("Name"))
        name_alias = from_union([lambda x: from_list(AbstractAliasNames.from_dict, x), from_none], obj.get("NameAlias"))
        persistable_reference = from_union([from_str, from_none], obj.get("PersistableReference"))
        ogc_well_known_text2 = from_union([from_str, from_none], obj.get("OGCWellKnownText2"))
        preferred_usage = from_union([PreferredUsage.from_dict, from_none], obj.get("PreferredUsage"))
        projection = from_union([Projection.from_dict, from_none], obj.get("Projection"))
        revision_date = from_union([from_datetime, from_none], obj.get("RevisionDate"))
        source_crs = from_union([SourceCRS.from_dict, from_none], obj.get("SourceCRS"))
        target_crs = from_union([TargetCRS.from_dict, from_none], obj.get("TargetCRS"))
        transformation = from_union([BoundTransformation.from_dict, from_none], obj.get("Transformation"))
        usages = from_union([lambda x: from_list(Usage.from_dict, x), from_none], obj.get("Usages"))
        vertical_crs = from_union([VerticalCRS.from_dict, from_none], obj.get("VerticalCRS"))
        wgs84_coordinates = from_union([lambda x: from_dict(lambda x: x, x), from_none], obj.get("Wgs84Coordinates"))
        return CoordinateReferenceSystem(attribution_authority, attribution_publication, attribution_revision, base_crs, code, code_as_number, code_space, commit_date, coordinate_reference_system_type, coordinate_system, datum, datum_ensemble, description, horizontal_crs, o_id, inactive_indicator, information_source, kind, name, name_alias, persistable_reference, ogc_well_known_text2, preferred_usage, projection, revision_date, source_crs, target_crs, transformation, usages, vertical_crs, wgs84_coordinates)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AttributionAuthority"] = from_union([from_str, from_none], self.attribution_authority)
        result["AttributionPublication"] = from_union([from_str, from_none], self.attribution_publication)
        result["AttributionRevision"] = from_union([from_str, from_none], self.attribution_revision)
        result["BaseCRS"] = from_union([lambda x: to_class(BaseCRS, x), from_none], self.base_crs)
        result["Code"] = from_union([from_str, from_none], self.code)
        result["CodeAsNumber"] = from_union([from_int, from_none], self.code_as_number)
        result["CodeSpace"] = from_union([from_str, from_none], self.code_space)
        result["CommitDate"] = from_union([lambda x: x.isoformat(), from_none], self.commit_date)
        result["CoordinateReferenceSystemType"] = from_union([lambda x: to_enum(CRSType, x), from_none], self.coordinate_reference_system_type)
        result["CoordinateSystem"] = from_union([lambda x: to_class(CoordinateSystem, x), from_none], self.coordinate_system)
        result["Datum"] = from_union([lambda x: to_class(Datum, x), from_none], self.datum)
        result["DatumEnsemble"] = from_union([lambda x: to_class(DatumEnsemble, x), from_none], self.datum_ensemble)
        result["Description"] = from_union([from_str, from_none], self.description)
        result["HorizontalCRS"] = from_union([lambda x: to_class(HorizontalCRS, x), from_none], self.horizontal_crs)
        result["ID"] = from_union([from_str, from_none], self.id)
        result["InactiveIndicator"] = from_union([from_bool, from_none], self.inactive_indicator)
        result["InformationSource"] = from_union([from_str, from_none], self.information_source)
        result["Kind"] = from_union([from_str, from_none], self.kind)
        result["Name"] = from_union([from_str, from_none], self.name)
        result["NameAlias"] = from_union([lambda x: from_list(lambda x: to_class(AbstractAliasNames, x), x), from_none], self.name_alias)
        result["PersistableReference"] = from_union([from_str, from_none], self.persistable_reference)
        result["OGCWellKnownText2"] = from_union([from_str, from_none], self.ogc_well_known_text2)
        result["PreferredUsage"] = from_union([lambda x: to_class(PreferredUsage, x), from_none], self.preferred_usage)
        result["Projection"] = from_union([lambda x: to_class(Projection, x), from_none], self.projection)
        result["RevisionDate"] = from_union([lambda x: x.isoformat(), from_none], self.revision_date)
        if self.revision_date and not result["RevisionDate"].endswith('+00:00'):
            result["RevisionDate"] += "+00:00"
        result["SourceCRS"] = from_union([lambda x: to_class(SourceCRS, x), from_none], self.source_crs)
        result["TargetCRS"] = from_union([lambda x: to_class(TargetCRS, x), from_none], self.target_crs)
        result["Transformation"] = from_union([lambda x: to_class(BoundTransformation, x), from_none], self.transformation)
        result["Usages"] = from_union([lambda x: from_list(lambda x: to_class(Usage, x), x), from_none], self.usages)
        result["VerticalCRS"] = from_union([lambda x: to_class(VerticalCRS, x), from_none], self.vertical_crs)
        result["Wgs84Coordinates"] = from_union([lambda x: from_dict(lambda x: x, x), from_none], self.wgs84_coordinates)
        return result


def coordinate_reference_system_from_dict(s: Any) -> CoordinateReferenceSystem:
    return CoordinateReferenceSystem.from_dict(s)


def coordinate_reference_system_to_dict(x: CoordinateReferenceSystem) -> Any:
    crs = to_class(CoordinateReferenceSystem, x)
    return {k: v for k, v in crs.items() if v is not None}
