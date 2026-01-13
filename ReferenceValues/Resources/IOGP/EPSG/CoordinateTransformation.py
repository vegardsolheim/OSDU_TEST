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
#     result = coordinate_transformation_from_dict(json.loads(json_string))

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


def from_list(f: Callable[[Any], T], x: Any) -> List[T]:
    assert isinstance(x, list)
    return [f(y) for y in x]


def from_bool(x: Any) -> bool:
    assert isinstance(x, bool)
    return x


def from_dict(f: Callable[[Any], T], x: Any) -> Dict[str, T]:
    assert isinstance(x, dict)
    return { k: f(v) for (k, v) in x.items() }


def to_enum(c: Type[EnumT], x: Any) -> EnumT:
    assert isinstance(x, c)
    return x.value


@dataclass
class ConcatenatedTransformationAuthorityCode:
    """The Transformation authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The transformation authority governing the 'Code'."""
    authority: Optional[str] = None
    """The transformation code assigned by the 'Authority'."""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'ConcatenatedTransformationAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return ConcatenatedTransformationAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class ConcatenatedTransformation:
    """The Transformation authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[ConcatenatedTransformationAuthorityCode] = None
    """The Transformation name as part of this concatenated operation list."""
    name: Optional[str] = None
    """The relationship to the single Transformation item in the list of concatenated
    transformations.
    """
    transformation_id: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'ConcatenatedTransformation':
        assert isinstance(obj, dict)
        authority_code = from_union([ConcatenatedTransformationAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        name = from_union([from_str, from_none], obj.get("Name"))
        transformation_id = from_union([from_str, from_none], obj.get("TransformationID"))
        return ConcatenatedTransformation(authority_code, name, transformation_id)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(ConcatenatedTransformationAuthorityCode, x), from_none], self.authority_code)
        result["Name"] = from_union([from_str, from_none], self.name)
        result["TransformationID"] = from_union([from_str, from_none], self.transformation_id)
        return result


class CTType(Enum):
    """The type of coordinate transformation. This is an enumeration of concrete sub-types.
    Transformation is a single operation between a source and a target geodetic CRS;
    ConcatenatedOperation is a chained set of Transformations.
    """
    CONCATENATED_OPERATION = "ConcatenatedOperation"
    TRANSFORMATION = "Transformation"


@dataclass
class MethodAuthorityCode:
    """The method authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    """The authority governing the 'Code'."""
    authority: Optional[str] = None
    """EPSG Method code in case of CoordinateTransformationType == Transformation"""
    code: Optional[int] = None

    @staticmethod
    def from_dict(obj: Any) -> 'MethodAuthorityCode':
        assert isinstance(obj, dict)
        authority = from_union([from_str, from_none], obj.get("Authority"))
        code = from_union([from_int, from_none], obj.get("Code"))
        return MethodAuthorityCode(authority, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Authority"] = from_union([from_str, from_none], self.authority)
        result["Code"] = from_union([from_int, from_none], self.code)
        return result


@dataclass
class TransformationMethod:
    """The Transformation method; "Concatenated" for CoordinateTransformationType ==
    ConcatenatedOperation; EPSG method code and name for CoordinateTransformationType ==
    Transformation.
    """
    """The method authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[MethodAuthorityCode] = None
    """The Transformation method name; "Concatenated" for CoordinateTransformationType ==
    ConcatenatedOperation; EPSG method code and name for CoordinateTransformationType ==
    Transformation.
    """
    name: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'TransformationMethod':
        assert isinstance(obj, dict)
        authority_code = from_union([MethodAuthorityCode.from_dict, from_none], obj.get("AuthorityCode"))
        name = from_union([from_str, from_none], obj.get("Name"))
        return TransformationMethod(authority_code, name)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AuthorityCode"] = from_union([lambda x: to_class(MethodAuthorityCode, x), from_none], self.authority_code)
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
    """The Preferred Usage authority code, corresponding to the ISO19111 ID and 'projjson' id."""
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
    """The Scope authority code, corresponding to the ISO19111 ID and 'projjson' id."""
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
    """The Scope authority code, corresponding to the ISO19111 ID and 'projjson' id."""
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
    """Scope and extent information about the described transformation."""
    """The Preferred Usage authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[PreferredUsageAuthorityCode] = None
    """Extent or area of use information."""
    extent: Optional[PreferredExtent] = None
    """The name of the Usage."""
    name: Optional[str] = None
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
class SourceCRSAuthorityCode:
    """The source CRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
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
    """The source CRS of the Transformation."""
    """The source CRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[SourceCRSAuthorityCode] = None
    """The name of the source CRS."""
    name: Optional[str] = None
    """The relationship to the source CoordinateReferenceSystem."""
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
    """The target CRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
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
    """The target CRS of this Transformation."""
    """The target CRS authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[TargetCRSAuthorityCode] = None
    """The name of the target CRS."""
    name: Optional[str] = None
    """The relationship to the target CRS."""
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
    """Scope and extent information about the described transformation."""
    """The Usage authority code, corresponding to the ISO19111 ID and 'projjson' id."""
    authority_code: Optional[UsageAuthorityCode] = None
    """Extent or area of use information."""
    extent: Optional[Extent] = None
    """The name of the Usage."""
    name: Optional[str] = None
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
class CoordinateTransformation:
    """Used to describe a coordinate operation between two geodetic CRSs. The type is identified
    by CoordinateTransformationType (used by the system) and Kind facing the end-user. The
    Code is according to OSDU standard a string, the EPSG standard number is available via
    the CodeAsNumber property. Description carries EPSG's Remark. AttributionAuthority
    carries EPSG's DataSource. AliasNames carry the EPSG Alias contents.
    """
    """The accuracy of the transformation expressed in meters."""
    accuracy: Optional[float] = None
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
    """The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR."""
    code: Optional[str] = None
    """The code as number as opposed to the Code defined as a string."""
    code_as_number: Optional[int] = None
    """The namespace or authority name governing this Transformation definition, e.g. EPSG for
    contents from the EPSG Geodetic Parameter Dataset.
    """
    code_space: Optional[str] = None
    """For reference values published and governed by OSDU: The date and time the record was
    committed into the OSDU member GitLab reference-values repository. The sole purpose of
    this date is to optimise the OSDU milestone upgrades. It allows the upgrade code to
    figure out whether or not the record must be PUT into reference value storage.
    """
    commit_date: Optional[datetime] = None
    """Only populated for CoordinateTransformationType == ConcatenatedOperation: the ordered
    list of chained transformations.
    """
    concatenated_transformations: Optional[List[ConcatenatedTransformation]] = None
    """The type of coordinate transformation. This is an enumeration of concrete sub-types.
    Transformation is a single operation between a source and a target geodetic CRS;
    ConcatenatedOperation is a chained set of Transformations.
    """
    coordinate_transformation_type: Optional[CTType] = None
    """The name of the transformation version or variant"""
    coord_tfm_version: Optional[str] = None
    """The text which describes a NAME TYPE in detail."""
    description: Optional[str] = None
    """Native identifier from a Master Data Management System or other trusted source external
    to OSDU - stored here in order to allow for multi-system connection and synchronization.
    If used, the "Source" property should identify that source system.
    """
    trf_id: Optional[str] = None
    """By default reference values are considered as 'active'. An absent 'InactiveIndicator'
    property value means the reference value is in active use. When 'InactiveIndicator' is
    set true the reverence value is no longer in use and should no longer be offered as a
    choice.
    """
    inactive_indicator: Optional[bool] = None
    """The InformationSource providing the Transformation definition if different from
    AttributionAuthority.
    """
    information_source: Optional[str] = None
    """The kind of Transformation, e.g. Transformation, Concatenated Transformation."""
    kind: Optional[str] = None
    """The Transformation method; "Concatenated" for CoordinateTransformationType ==
    ConcatenatedOperation; EPSG method code and name for CoordinateTransformationType ==
    Transformation.
    """
    method: Optional[TransformationMethod] = None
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
    """Scope and extent information about the described transformation."""
    preferred_usage: Optional[PreferredUsage] = None
    """The revision date of this Transformation."""
    revision_date: Optional[datetime] = None
    """The source CRS of the Transformation."""
    source_crs: Optional[SourceCRS] = None
    """The target CRS of this Transformation."""
    target_crs: Optional[TargetCRS] = None
    """Contextual information about scope and extent/area of use."""
    usages: Optional[List[Usage]] = None
    """The Transformation variant number."""
    variant: Optional[int] = None
    """The 2-dimensional bounding box derived from the extent (Polygon or MultiPolygon) based on
    WGS 84 (EPSG:4326). The schema of this substructure is identical to the GeoJSON
    FeatureCollection https://geojson.org/schema/FeatureCollection.json. The coordinate
    sequence follows GeoJSON standard, i.e. longitude, latitude. CoordinateTransformations
    with an extent crossing the anti-meridian are represented by a MultiPolygon.
    """
    wgs84_coordinates: Optional[Dict[str, Any]] = None

    @staticmethod
    def from_dict(obj: Any) -> 'CoordinateTransformation':
        assert isinstance(obj, dict)
        accuracy = from_union([from_float, from_none], obj.get("Accuracy"))
        attribution_authority = from_union([from_str, from_none], obj.get("AttributionAuthority"))
        attribution_publication = from_union([from_str, from_none], obj.get("AttributionPublication"))
        attribution_revision = from_union([from_str, from_none], obj.get("AttributionRevision"))
        code = from_union([from_str, from_none], obj.get("Code"))
        code_as_number = from_union([from_int, from_none], obj.get("CodeAsNumber"))
        code_space = from_union([from_str, from_none], obj.get("CodeSpace"))
        commit_date = from_union([from_datetime, from_none], obj.get("CommitDate"))
        concatenated_transformations = from_union([lambda x: from_list(ConcatenatedTransformation.from_dict, x), from_none], obj.get("ConcatenatedTransformations"))
        coordinate_transformation_type = from_union([CTType, from_none], obj.get("CoordinateTransformationType"))
        coord_tfm_version = from_union([from_str, from_none], obj.get("CoordTfmVersion"))
        description = from_union([from_str, from_none], obj.get("Description"))
        trf_id = from_union([from_str, from_none], obj.get("ID"))
        inactive_indicator = from_union([from_bool, from_none], obj.get("InactiveIndicator"))
        information_source = from_union([from_str, from_none], obj.get("InformationSource"))
        kind = from_union([from_str, from_none], obj.get("Kind"))
        method = from_union([TransformationMethod.from_dict, from_none], obj.get("Method"))
        name = from_union([from_str, from_none], obj.get("Name"))
        name_alias = from_union([lambda x: from_list(AbstractAliasNames.from_dict, x), from_none], obj.get("NameAlias"))
        persistable_reference = from_union([from_str, from_none], obj.get("PersistableReference"))
        ogc_well_known_text2 = from_union([from_str, from_none], obj.get("OGCWellKnownText2"))
        preferred_usage = from_union([PreferredUsage.from_dict, from_none], obj.get("PreferredUsage"))
        revision_date = from_union([from_datetime, from_none], obj.get("RevisionDate"))
        source_crs = from_union([SourceCRS.from_dict, from_none], obj.get("SourceCRS"))
        target_crs = from_union([TargetCRS.from_dict, from_none], obj.get("TargetCRS"))
        usages = from_union([lambda x: from_list(Usage.from_dict, x), from_none], obj.get("Usages"))
        variant = from_union([from_int, from_none], obj.get("Variant"))
        wgs84_coordinates = from_union([lambda x: from_dict(lambda x: x, x), from_none], obj.get("Wgs84Coordinates"))
        return CoordinateTransformation(accuracy, attribution_authority, attribution_publication, attribution_revision, code, code_as_number, code_space, commit_date, concatenated_transformations, coordinate_transformation_type, coord_tfm_version, description, trf_id, inactive_indicator, information_source, kind, method, name, name_alias, persistable_reference, ogc_well_known_text2, preferred_usage, revision_date, source_crs, target_crs, usages, variant, wgs84_coordinates)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Accuracy"] = from_union([to_float, from_none], self.accuracy)
        result["AttributionAuthority"] = from_union([from_str, from_none], self.attribution_authority)
        result["AttributionPublication"] = from_union([from_str, from_none], self.attribution_publication)
        result["AttributionRevision"] = from_union([from_str, from_none], self.attribution_revision)
        result["Code"] = from_union([from_str, from_none], self.code)
        result["CodeAsNumber"] = from_union([from_int, from_none], self.code_as_number)
        result["CodeSpace"] = from_union([from_str, from_none], self.code_space)
        result["CommitDate"] = from_union([lambda x: x.isoformat(), from_none], self.commit_date)
        result["ConcatenatedTransformations"] = from_union([lambda x: from_list(lambda x: to_class(ConcatenatedTransformation, x), x), from_none], self.concatenated_transformations)
        result["CoordinateTransformationType"] = from_union([lambda x: to_enum(CTType, x), from_none], self.coordinate_transformation_type)
        result["CoordTfmVersion"] = from_union([from_str, from_none], self.coord_tfm_version)
        result["Description"] = from_union([from_str, from_none], self.description)
        result["ID"] = from_union([from_str, from_none], self.trf_id)
        result["InactiveIndicator"] = from_union([from_bool, from_none], self.inactive_indicator)
        result["InformationSource"] = from_union([from_str, from_none], self.information_source)
        result["Kind"] = from_union([from_str, from_none], self.kind)
        result["Method"] = from_union([lambda x: to_class(TransformationMethod, x), from_none], self.method)
        result["Name"] = from_union([from_str, from_none], self.name)
        result["NameAlias"] = from_union([lambda x: from_list(lambda x: to_class(AbstractAliasNames, x), x), from_none], self.name_alias)
        result["PersistableReference"] = from_union([from_str, from_none], self.persistable_reference)
        result["OGCWellKnownText2"] = from_union([from_str, from_none], self.ogc_well_known_text2)
        result["PreferredUsage"] = from_union([lambda x: to_class(PreferredUsage, x), from_none], self.preferred_usage)
        result["RevisionDate"] = from_union([lambda x: x.isoformat(), from_none], self.revision_date)
        if self.revision_date and not result["RevisionDate"].endswith('+00:00'):
            result["RevisionDate"] += "+00:00"
        result["SourceCRS"] = from_union([lambda x: to_class(SourceCRS, x), from_none], self.source_crs)
        result["TargetCRS"] = from_union([lambda x: to_class(TargetCRS, x), from_none], self.target_crs)
        result["Usages"] = from_union([lambda x: from_list(lambda x: to_class(Usage, x), x), from_none], self.usages)
        result["Variant"] = from_union([from_int, from_none], self.variant)
        result["Wgs84Coordinates"] = from_union([lambda x: from_dict(lambda x: x, x), from_none], self.wgs84_coordinates)
        return result


def coordinate_transformation_from_dict(s: Any) -> CoordinateTransformation:
    return CoordinateTransformation.from_dict(s)


def coordinate_transformation_to_dict(x: CoordinateTransformation) -> Any:
    return to_class(CoordinateTransformation, x)
