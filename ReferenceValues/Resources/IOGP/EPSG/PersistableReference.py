# To use this code, make sure you
#
#     import json
#
# and then, to convert JSON from a string, do
#
#     result = persistable_reference_from_dict(json.loads(json_string))

from dataclasses import dataclass
from typing import Any, Optional, List, TypeVar, Type, cast, Callable
from enum import Enum

T = TypeVar("T")
EnumT = TypeVar("EnumT", bound=Enum)


def from_float(x: Any) -> float:
    assert isinstance(x, (float, int)) and not isinstance(x, bool)
    return float(x)


def to_float(x: Any) -> float:
    assert isinstance(x, float)
    return x


def from_str(x: Any) -> str:
    assert isinstance(x, str)
    return x


def to_enum(c: Type[EnumT], x: Any) -> EnumT:
    assert isinstance(x, c)
    return x.value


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


def to_class(c: Type[T], x: Any) -> dict:
    assert isinstance(x, c)
    return cast(Any, x).to_dict()


def from_list(f: Callable[[Any], T], x: Any) -> List[T]:
    assert isinstance(x, list)
    return [f(y) for y in x]


@dataclass
class Abcd:
    """ABCD parameter container."""
    """The A parameter; formula: y = (A+B*x)/(C+D*x)"""
    a: float
    """The B parameter; formula: y = (A+B*x)/(C+D*x)"""
    b: float
    """The C parameter; formula: y = (A+B*x)/(C+D*x)"""
    c: float
    """The D parameter; formula: y = (A+B*x)/(C+D*x)"""
    d: float

    @staticmethod
    def from_dict(obj: Any) -> 'Abcd':
        assert isinstance(obj, dict)
        a = from_float(obj.get("a"))
        b = from_float(obj.get("b"))
        c = from_float(obj.get("c"))
        d = from_float(obj.get("d"))
        return Abcd(a, b, c, d)

    def to_dict(self) -> dict:
        result: dict = {}
        result["a"] = to_float(self.a)
        result["b"] = to_float(self.b)
        result["c"] = to_float(self.c)
        result["d"] = to_float(self.d)
        return result


@dataclass
class AuthorityCode:
    """The authority code for this item.

    The AuthorityCode for this item.
    """
    """The name of the authority issuing the code."""
    auth: str
    """The code issued by the authority."""
    code: str

    @staticmethod
    def from_dict(obj: Any) -> 'AuthorityCode':
        assert isinstance(obj, dict)
        auth = from_str(obj.get("auth"))
        code = from_str(obj.get("code"))
        return AuthorityCode(auth, code)

    def to_dict(self) -> dict:
        result: dict = {}
        result["auth"] = from_str(self.auth)
        result["code"] = from_str(self.code)
        return result


class BaseMeasurementType(Enum):
    """The type identifier, fixed to 'UM'."""
    UM = "UM"


@dataclass
class Measurement:
    """The unit's base measurement.

    A measurement. It is a base measurement, also called dimension, if the 'ancestry' is
    'root', a child measurement if the 'ancestry' contains more than one '.'-separated
    measurement names.
    """
    """The ancestry of this dimension, unit quantity or measurement. Parent and child
    measurements are separated by a '.' symbol. An ancestry without a '.' is a base
    measurement or dimension.
    """
    ancestry: str
    """The type identifier, fixed to 'UM'."""
    type: BaseMeasurementType

    @staticmethod
    def from_dict(obj: Any) -> 'Measurement':
        assert isinstance(obj, dict)
        ancestry = from_str(obj.get("ancestry"))
        type = BaseMeasurementType(obj.get("type"))
        return Measurement(ancestry, type)

    def to_dict(self) -> dict:
        result: dict = {}
        result["ancestry"] = from_str(self.ancestry)
        result["type"] = to_enum(BaseMeasurementType, self.type)
        return result


class SingleCTType(Enum):
    """The type identifier, fixed to 'ST'."""
    ST = "ST"


@dataclass
class SingleCT:
    """The ordered list of cartographic transformations.

    Single cartographic transformation.

    Single Transformation, which binds the late-bound CRS (lbCRS) to WGS 84. If absent, a
    compound transformation (compoundCT) must be present.
    """
    """The name of the simple cartographic transformation."""
    name: str
    """The type identifier, fixed to 'ST'."""
    type: SingleCTType
    """The well-known text (Esri style) defining this transformation."""
    wkt: str
    """The authority code for this item."""
    auth_code: Optional[AuthorityCode] = None
    """The engine version issuing the definition."""
    ver: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'SingleCT':
        assert isinstance(obj, dict)
        name = from_str(obj.get("name"))
        type = SingleCTType(obj.get("type"))
        wkt = from_str(obj.get("wkt"))
        auth_code = from_union([AuthorityCode.from_dict, from_none], obj.get("authCode"))
        ver = from_union([from_str, from_none], obj.get("ver"))
        return SingleCT(name, type, wkt, auth_code, ver)

    def to_dict(self) -> dict:
        result: dict = {}
        result["name"] = from_str(self.name)
        result["type"] = to_enum(SingleCTType, self.type)
        result["wkt"] = from_str(self.wkt)
        result["authCode"] = from_union([lambda x: to_class(AuthorityCode, x), from_none], self.auth_code)
        result["ver"] = from_union([from_str, from_none], self.ver)
        return result


class Policy(Enum):
    """The transformation policy - concatenated or fallback."""
    CONCATENATED = "Concatenated"
    FALLBACK = "Fallback"


class CompoundCTType(Enum):
    """The type identifier, fixed to 'CT'."""
    CT = "CT"


@dataclass
class CompoundCT:
    """Compound transformation, which binds the late-bound CRS (lbCRS) to WGS 84. If absent, a
    single transformation (singleCT) must be present.

    Compound cartographic transformation.
    """
    """The ordered list of cartographic transformations."""
    cts: List[SingleCT]
    """The name of the compound cartographic transformation."""
    name: str
    """The transformation policy - concatenated or fallback."""
    policy: Policy
    """The type identifier, fixed to 'CT'."""
    type: CompoundCTType
    """The authority code for this item."""
    auth_code: Optional[AuthorityCode] = None
    """The engine version issuing the definition."""
    ver: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'CompoundCT':
        assert isinstance(obj, dict)
        cts = from_list(SingleCT.from_dict, obj.get("cts"))
        name = from_str(obj.get("name"))
        policy = Policy(obj.get("policy"))
        type = CompoundCTType(obj.get("type"))
        auth_code = from_union([AuthorityCode.from_dict, from_none], obj.get("authCode"))
        ver = from_union([from_str, from_none], obj.get("ver"))
        return CompoundCT(cts, name, policy, type, auth_code, ver)

    def to_dict(self) -> dict:
        result: dict = {}
        result["cts"] = from_list(lambda x: to_class(SingleCT, x), self.cts)
        result["name"] = from_str(self.name)
        result["policy"] = to_enum(Policy, self.policy)
        result["type"] = to_enum(CompoundCTType, self.type)
        result["authCode"] = from_union([lambda x: to_class(AuthorityCode, x), from_none], self.auth_code)
        result["ver"] = from_union([from_str, from_none], self.ver)
        return result


class HorzLateBoundCRSType(Enum):
    """The type identifier, fixed to 'LBC'."""
    LBC = "LBC"


@dataclass
class LateBoundCRS:
    """Late-bound coordinate reference system, i.e. a CRS without a transformation binding to
    WGS 84.

    Late-bound CRS, which is bound to a single (singleCT) or compound (compoundCT)
    transformation to WGS 84.

    The horizontal CRS of a Compound CRS as late-bound CRS. If 'horzLateBoundCRS' is
    non-null, 'horzEarlyBoundCRS' must be null.

    The vertical CRS of the Compound CRS as late-bound CRS. If 'vertLateBoundCRS' is
    non-null, 'vertEarlyBoundCRS' must be null.
    """
    """The name of the late-bound coordinate reference system."""
    name: str
    """The type identifier, fixed to 'LBC'."""
    type: HorzLateBoundCRSType
    """Well-known text (Esri style) of the late-bound coordinate reference system."""
    wkt: str
    """The authority code for this item."""
    auth_code: Optional[AuthorityCode] = None
    """The engine version issuing the definition."""
    ver: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'LateBoundCRS':
        assert isinstance(obj, dict)
        name = from_str(obj.get("name"))
        type = HorzLateBoundCRSType(obj.get("type"))
        wkt = from_str(obj.get("wkt"))
        auth_code = from_union([AuthorityCode.from_dict, from_none], obj.get("authCode"))
        ver = from_union([from_str, from_none], obj.get("ver"))
        return LateBoundCRS(name, type, wkt, auth_code, ver)

    def to_dict(self) -> dict:
        result: dict = {}
        result["name"] = from_str(self.name)
        result["type"] = to_enum(HorzLateBoundCRSType, self.type)
        result["wkt"] = from_str(self.wkt)
        result["authCode"] = from_union([lambda x: to_class(AuthorityCode, x), from_none], self.auth_code)
        result["ver"] = from_union([from_str, from_none], self.ver)
        return result


class HorzEarlyBoundCRSType(Enum):
    """The type identifier, fixed to 'EBC'."""
    EBC = "EBC"


@dataclass
class EarlyBoundCRS:
    """Early-bound coordinate reference system, i.e. a CRS with a transformation binding to WGS
    84

    The horizontal CRS of a Compound CRS as early-bound CRS. If 'horzEarlyBoundCRS' is
    non-null, 'horzLateBoundCRS' must be null.

    The vertical CRS of the Compound CRS as early-bound CRS. If 'vertEarlyBoundCRS' is
    non-null, 'vertLateBoundCRS' must be null.
    """
    """Late-bound CRS, which is bound to a single (singleCT) or compound (compoundCT)
    transformation to WGS 84.
    """
    late_bound_crs: LateBoundCRS
    """The name of the early-bound coordinate reference system."""
    name: str
    """The type identifier, fixed to 'EBC'."""
    type: HorzEarlyBoundCRSType
    """The authority code for this item."""
    auth_code: Optional[AuthorityCode] = None
    """Compound transformation, which binds the late-bound CRS (lbCRS) to WGS 84. If absent, a
    single transformation (singleCT) must be present.
    """
    compound_ct: Optional[CompoundCT] = None
    """Single Transformation, which binds the late-bound CRS (lbCRS) to WGS 84. If absent, a
    compound transformation (compoundCT) must be present.
    """
    single_ct: Optional[SingleCT] = None
    """The engine version issuing the definition."""
    ver: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'EarlyBoundCRS':
        assert isinstance(obj, dict)
        late_bound_crs = LateBoundCRS.from_dict(obj.get("lateBoundCRS"))
        name = from_str(obj.get("name"))
        type = HorzEarlyBoundCRSType(obj.get("type"))
        auth_code = from_union([AuthorityCode.from_dict, from_none], obj.get("authCode"))
        compound_ct = from_union([CompoundCT.from_dict, from_none], obj.get("compoundCT"))
        single_ct = from_union([SingleCT.from_dict, from_none], obj.get("singleCT"))
        ver = from_union([from_str, from_none], obj.get("ver"))
        return EarlyBoundCRS(late_bound_crs, name, type, auth_code, compound_ct, single_ct, ver)

    def to_dict(self) -> dict:
        result: dict = {}
        result["lateBoundCRS"] = to_class(LateBoundCRS, self.late_bound_crs)
        result["name"] = from_str(self.name)
        result["type"] = to_enum(HorzEarlyBoundCRSType, self.type)
        result["authCode"] = from_union([lambda x: to_class(AuthorityCode, x), from_none], self.auth_code)
        result["compoundCT"] = from_union([lambda x: to_class(CompoundCT, x), from_none], self.compound_ct)
        result["singleCT"] = from_union([lambda x: to_class(SingleCT, x), from_none], self.single_ct)
        result["ver"] = from_union([from_str, from_none], self.ver)
        return result


@dataclass
class ScaleOffset:
    """Scale Offset parameter container."""
    """The offset; formula:  y = scale*(x-offset)"""
    offset: float
    """The scale factor; formula:  y = scale*(x-offset)"""
    scale: float

    @staticmethod
    def from_dict(obj: Any) -> 'ScaleOffset':
        assert isinstance(obj, dict)
        offset = from_float(obj.get("offset"))
        scale = from_float(obj.get("scale"))
        return ScaleOffset(offset, scale)

    def to_dict(self) -> dict:
        result: dict = {}
        result["offset"] = to_float(self.offset)
        result["scale"] = to_float(self.scale)
        return result


class PersistableReferenceType(Enum):
    """The type identifier and discriminator, fixed for a specific type'.

    The type identifier, fixed to 'LBC'.

    The type identifier, fixed to 'EBC'.

    The type identifier. fixed to 'CC'.

    The type identifier, fixed to 'USO'.

    The type identifier, fixed to 'UAD'.

    The type identifier, fixed to 'UM'.

    The type identifier. Fixed to 'DAT'.

    The type identifier. Fixed to 'DTM'.
    """
    CC = "CC"
    DAT = "DAT"
    DTM = "DTM"
    EBC = "EBC"
    LBC = "LBC"
    UAD = "UAD"
    UM = "UM"
    USO = "USO"


@dataclass
class PersistableReference:
    """The schema for PersistableReferences of various specializations. The all variants contain
    a property "type", which can be used to parse into a specific class. JSON structures are
    string-serialized and used as self-contained frame-of-reference descriptions and are used
    e.g. in abstract/AbstractMetaItem.

    Late-bound coordinate reference system, i.e. a CRS without a transformation binding to
    WGS 84.

    Late-bound CRS, which is bound to a single (singleCT) or compound (compoundCT)
    transformation to WGS 84.

    The horizontal CRS of a Compound CRS as late-bound CRS. If 'horzLateBoundCRS' is
    non-null, 'horzEarlyBoundCRS' must be null.

    The vertical CRS of the Compound CRS as late-bound CRS. If 'vertLateBoundCRS' is
    non-null, 'vertEarlyBoundCRS' must be null.

    Early-bound coordinate reference system, i.e. a CRS with a transformation binding to WGS
    84

    The horizontal CRS of a Compound CRS as early-bound CRS. If 'horzEarlyBoundCRS' is
    non-null, 'horzLateBoundCRS' must be null.

    The vertical CRS of the Compound CRS as early-bound CRS. If 'vertEarlyBoundCRS' is
    non-null, 'vertLateBoundCRS' must be null.

    Compound coordinate reference system aggregating a horizontal to a vertical CRS.

    A unit of measure, scale, offset parameterized.

    A unit of measure in Energistics ABCD parameterization.

    The unit's base measurement.

    A measurement. It is a base measurement, also called dimension, if the 'ancestry' is
    'root', a child measurement if the 'ancestry' contains more than one '.'-separated
    measurement names.

    A set of references describing date reference.

    A set of references describing date-time and time zone references.
    """
    """The type identifier and discriminator, fixed for a specific type'.

    The type identifier, fixed to 'LBC'.

    The type identifier, fixed to 'EBC'.

    The type identifier. fixed to 'CC'.

    The type identifier, fixed to 'USO'.

    The type identifier, fixed to 'UAD'.

    The type identifier, fixed to 'UM'.

    The type identifier. Fixed to 'DAT'.

    The type identifier. Fixed to 'DTM'.
    """
    type: PersistableReferenceType
    """The authority code for this item."""
    auth_code: Optional[AuthorityCode] = None
    """The name of the late-bound coordinate reference system.

    The name of the early-bound coordinate reference system.

    The name of the compound coordinate reference system.
    """
    name: Optional[str] = None
    """The engine version issuing the definition."""
    ver: Optional[str] = None
    """Well-known text (Esri style) of the late-bound coordinate reference system."""
    wkt: Optional[str] = None
    """Compound transformation, which binds the late-bound CRS (lbCRS) to WGS 84. If absent, a
    single transformation (singleCT) must be present.
    """
    compound_ct: Optional[CompoundCT] = None
    """Late-bound CRS, which is bound to a single (singleCT) or compound (compoundCT)
    transformation to WGS 84.
    """
    late_bound_crs: Optional[LateBoundCRS] = None
    """Single Transformation, which binds the late-bound CRS (lbCRS) to WGS 84. If absent, a
    compound transformation (compoundCT) must be present.
    """
    single_ct: Optional[SingleCT] = None
    """The horizontal CRS of a Compound CRS as early-bound CRS. If 'horzEarlyBoundCRS' is
    non-null, 'horzLateBoundCRS' must be null.
    """
    horz_early_bound_crs: Optional[EarlyBoundCRS] = None
    """The horizontal CRS of a Compound CRS as late-bound CRS. If 'horzLateBoundCRS' is
    non-null, 'horzEarlyBoundCRS' must be null.
    """
    horz_late_bound_crs: Optional[LateBoundCRS] = None
    """The vertical CRS of the Compound CRS as early-bound CRS. If 'vertEarlyBoundCRS' is
    non-null, 'vertLateBoundCRS' must be null.
    """
    vert_early_bound_crs: Optional[EarlyBoundCRS] = None
    """The vertical CRS of the Compound CRS as late-bound CRS. If 'vertLateBoundCRS' is
    non-null, 'vertEarlyBoundCRS' must be null.
    """
    vert_late_bound_crs: Optional[LateBoundCRS] = None
    """The unit's base measurement."""
    base_measurement: Optional[Measurement] = None
    """Scale Offset parameter container."""
    scale_offset: Optional[ScaleOffset] = None
    """The unit symbol or short name."""
    symbol: Optional[str] = None
    """ABCD parameter container."""
    abcd: Optional[Abcd] = None
    """The ancestry of this dimension, unit quantity or measurement. Parent and child
    measurements are separated by a '.' symbol. An ancestry without a '.' is a base
    measurement or dimension.
    """
    ancestry: Optional[str] = None
    """The date format specification follows
    https://docs.microsoft.com/en-us/dotnet/standard/base-types/custom-date-and-time-format-strings.

    The date-time format specification follows
    https://docs.microsoft.com/en-us/dotnet/standard/base-types/custom-date-and-time-format-strings.
    """
    format: Optional[str] = None
    """The time zone reference specification. For data in UTC or with UTC offset this is 'UTC'
    or the serialized Windows TimeZoneInfo.
    """
    time_zone: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'PersistableReference':
        assert isinstance(obj, dict)
        type = PersistableReferenceType(obj.get("type"))
        auth_code = from_union([AuthorityCode.from_dict, from_none], obj.get("authCode"))
        name = from_union([from_str, from_none], obj.get("name"))
        ver = from_union([from_str, from_none], obj.get("ver"))
        wkt = from_union([from_str, from_none], obj.get("wkt"))
        compound_ct = from_union([CompoundCT.from_dict, from_none], obj.get("compoundCT"))
        late_bound_crs = from_union([LateBoundCRS.from_dict, from_none], obj.get("lateBoundCRS"))
        single_ct = from_union([SingleCT.from_dict, from_none], obj.get("singleCT"))
        horz_early_bound_crs = from_union([EarlyBoundCRS.from_dict, from_none], obj.get("horzEarlyBoundCRS"))
        horz_late_bound_crs = from_union([LateBoundCRS.from_dict, from_none], obj.get("horzLateBoundCRS"))
        vert_early_bound_crs = from_union([EarlyBoundCRS.from_dict, from_none], obj.get("vertEarlyBoundCRS"))
        vert_late_bound_crs = from_union([LateBoundCRS.from_dict, from_none], obj.get("vertLateBoundCRS"))
        base_measurement = from_union([Measurement.from_dict, from_none], obj.get("baseMeasurement"))
        scale_offset = from_union([ScaleOffset.from_dict, from_none], obj.get("scaleOffset"))
        symbol = from_union([from_str, from_none], obj.get("symbol"))
        abcd = from_union([Abcd.from_dict, from_none], obj.get("abcd"))
        ancestry = from_union([from_str, from_none], obj.get("ancestry"))
        format = from_union([from_str, from_none], obj.get("format"))
        time_zone = from_union([from_str, from_none], obj.get("timeZone"))
        return PersistableReference(type, auth_code, name, ver, wkt, compound_ct, late_bound_crs, single_ct,
                                    horz_early_bound_crs, horz_late_bound_crs, vert_early_bound_crs,
                                    vert_late_bound_crs, base_measurement, scale_offset, symbol, abcd, ancestry, format,
                                    time_zone)

    def to_dict(self) -> dict:
        result: dict = {}
        result["type"] = to_enum(PersistableReferenceType, self.type)
        result["authCode"] = from_union([lambda x: to_class(AuthorityCode, x), from_none], self.auth_code)
        result["name"] = from_union([from_str, from_none], self.name)
        result["ver"] = from_union([from_str, from_none], self.ver)
        result["wkt"] = from_union([from_str, from_none], self.wkt)
        result["compoundCT"] = from_union([lambda x: to_class(CompoundCT, x), from_none], self.compound_ct)
        result["lateBoundCRS"] = from_union([lambda x: to_class(LateBoundCRS, x), from_none], self.late_bound_crs)
        result["singleCT"] = from_union([lambda x: to_class(SingleCT, x), from_none], self.single_ct)
        result["horzEarlyBoundCRS"] = from_union([lambda x: to_class(EarlyBoundCRS, x), from_none],
                                                 self.horz_early_bound_crs)
        result["horzLateBoundCRS"] = from_union([lambda x: to_class(LateBoundCRS, x), from_none],
                                                self.horz_late_bound_crs)
        result["vertEarlyBoundCRS"] = from_union([lambda x: to_class(EarlyBoundCRS, x), from_none],
                                                 self.vert_early_bound_crs)
        result["vertLateBoundCRS"] = from_union([lambda x: to_class(LateBoundCRS, x), from_none],
                                                self.vert_late_bound_crs)
        result["baseMeasurement"] = from_union([lambda x: to_class(Measurement, x), from_none], self.base_measurement)
        result["scaleOffset"] = from_union([lambda x: to_class(ScaleOffset, x), from_none], self.scale_offset)
        result["symbol"] = from_union([from_str, from_none], self.symbol)
        result["abcd"] = from_union([lambda x: to_class(Abcd, x), from_none], self.abcd)
        result["ancestry"] = from_union([from_str, from_none], self.ancestry)
        result["format"] = from_union([from_str, from_none], self.format)
        result["timeZone"] = from_union([from_str, from_none], self.time_zone)
        return result


def persistable_reference_from_dict(s: Any) -> PersistableReference:
    return PersistableReference.from_dict(s)


def persistable_reference_to_dict(x: PersistableReference) -> Any:
    return to_class(PersistableReference, x)
