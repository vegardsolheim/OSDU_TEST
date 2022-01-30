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
#     result = unit_of_measure_configuration_data_from_dict(json.loads(json_string))

from enum import Enum
from dataclasses import dataclass
from typing import Optional, Any, List, TypeVar, Callable, Type, cast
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


def from_list(f: Callable[[Any], T], x: Any) -> List[T]:
    assert isinstance(x, list)
    return [f(y) for y in x]


def from_int(x: Any) -> int:
    assert isinstance(x, int) and not isinstance(x, bool)
    return x


def to_enum(c: Type[EnumT], x: Any) -> EnumT:
    assert isinstance(x, c)
    return x.value


def to_class(c: Type[T], x: Any) -> dict:
    assert isinstance(x, c)
    return cast(Any, x).to_dict()


def from_datetime(x: Any) -> datetime:
    return dateutil.parser.parse(x)


def from_bool(x: Any) -> bool:
    assert isinstance(x, bool)
    return x


class NumericFormatType(Enum):
    """A hint how the number is expected to be presented, e.g., d or D for decimal, f or F for
    fixed point, e or E for exponential (scientific), or g or G for general (default). Not
    all languages support all codes in all cases - in principle the case means that the
    resulting case is transformed to upper case or lower case depending on the case of the
    NumericFormatType.
    """
    D = "d"
    E = "e"
    F = "f"
    G = "g"
    NUMERIC_FORMAT_TYPE_D = "D"
    NUMERIC_FORMAT_TYPE_E = "E"
    NUMERIC_FORMAT_TYPE_F = "F"
    NUMERIC_FORMAT_TYPE_G = "G"


@dataclass
class AbstractPropertyType:
    """If specified,Energistics PWLS 3 PropertyType implies a UnitQuantityID and offers a much
    finer scoping. PropertyType refers to a pair PropertyTypeID (typically a UUID) and a
    PropertyName. At least one of the fields UnitQuantityID, PropertyType and or
    PropertyNames must be populated. Scope narrows from UnitQuantityID, PropertyType to
    PropertyNames.

    A nested object holding the relationship to a PropertyType by id (uuid) and a derived,
    human-readable name.
    """
    """The name of the PropertyType, de-normalized, derived from the record referenced in
    PropertyTypeID.
    """
    name: Optional[str] = None
    """The relationship to the PropertyType reference data item, typically containing an
    Energistics PWLS 3 uuid. For better traceability and usability the property name is to be
    populated in the Name property.
    """
    property_type_id: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'AbstractPropertyType':
        assert isinstance(obj, dict)
        name = from_union([from_str, from_none], obj.get("Name"))
        property_type_id = from_union([from_str, from_none], obj.get("PropertyTypeID"))
        return AbstractPropertyType(name, property_type_id)

    def to_dict(self) -> dict:
        result: dict = {}
        result["Name"] = from_union([from_str, from_none], self.name)
        result["PropertyTypeID"] = from_union([from_str, from_none], self.property_type_id)
        return result


@dataclass
class Configuration:
    """A configuration for a UnitQuantity offering a sub-set of units and a default unit."""
    """The preferred sub-set of units, which are meaningful for the domain, app or user. This
    property is mandatory and must contain at least one element.
    """
    preferred_unit_i_ds: List[str]
    """The default UnitOfMeasure to be used for this measurement name. If empty, the first
    element of the mandatory PreferredUnitIDs array should be taken. The DefaultUnitID should
    be member of the PreferredUnitIDs array.
    """
    default_unit_id: Optional[str] = None
    """The name of the measurement."""
    name: Optional[str] = None
    """A hint how the number is expected to be presented, e.g., d or D for decimal, f or F for
    fixed point, e or E for exponential (scientific), or g or G for general (default). Not
    all languages support all codes in all cases - in principle the case means that the
    resulting case is transformed to upper case or lower case depending on the case of the
    NumericFormatType.
    """
    numeric_format_type: Optional[NumericFormatType] = None
    """The number of decimal digits for NumericFormatType f or F or e or E, or the number of
    significant digits in g or G. If populated in conjunction with NumericFormatType d or D,
    NumericPrecision defines the minimum number of digits. If the number has less digits than
    given by NumericPrecision, it is padded with leading zeroes.
    """
    numeric_precision: Optional[int] = None
    """The list of property names, to which this configuration should apply. At least one of the
    fields UnitQuantityID, PropertyType and or PropertyNames must be populated. Scope narrows
    from UnitQuantityID, PropertyType to PropertyNames.
    """
    property_names: Optional[List[str]] = None
    """If specified,Energistics PWLS 3 PropertyType implies a UnitQuantityID and offers a much
    finer scoping. PropertyType refers to a pair PropertyTypeID (typically a UUID) and a
    PropertyName. At least one of the fields UnitQuantityID, PropertyType and or
    PropertyNames must be populated. Scope narrows from UnitQuantityID, PropertyType to
    PropertyNames.
    """
    property_type: Optional[AbstractPropertyType] = None
    """The relationship to the UnitQuantity for this configuration. At least one of the fields
    UnitQuantityID, PropertyType and or PropertyNames must be populated. Scope narrows from
    UnitQuantityID, PropertyType to PropertyNames.
    """
    unit_quantity_id: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'Configuration':
        assert isinstance(obj, dict)
        preferred_unit_i_ds = from_list(from_str, obj.get("PreferredUnitIDs"))
        default_unit_id = from_union([from_str, from_none], obj.get("DefaultUnitID"))
        name = from_union([from_str, from_none], obj.get("Name"))
        numeric_format_type = from_union([NumericFormatType, from_none], obj.get("NumericFormatType"))
        numeric_precision = from_union([from_int, from_none], obj.get("NumericPrecision"))
        property_names = from_union([lambda x: from_list(from_str, x), from_none], obj.get("PropertyNames"))
        property_type = from_union([AbstractPropertyType.from_dict, from_none], obj.get("PropertyType"))
        unit_quantity_id = from_union([from_str, from_none], obj.get("UnitQuantityID"))
        return Configuration(preferred_unit_i_ds, default_unit_id, name, numeric_format_type, numeric_precision,
                             property_names, property_type, unit_quantity_id)

    def to_dict(self) -> dict:
        result: dict = {}
        result["PreferredUnitIDs"] = from_list(from_str, self.preferred_unit_i_ds)
        result["DefaultUnitID"] = from_union([from_str, from_none], self.default_unit_id)
        result["Name"] = from_union([from_str, from_none], self.name)
        result["NumericFormatType"] = from_union([lambda x: to_enum(NumericFormatType, x), from_none],
                                                 self.numeric_format_type)
        result["NumericPrecision"] = from_union([from_int, from_none], self.numeric_precision)
        result["PropertyNames"] = from_union([lambda x: from_list(from_str, x), from_none], self.property_names)
        result["PropertyType"] = from_union([lambda x: to_class(AbstractPropertyType, x), from_none],
                                            self.property_type)
        result["UnitQuantityID"] = from_union([from_str, from_none], self.unit_quantity_id)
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
    """A classification of alias names such as by role played or type of source, such as
    regulatory name, regulatory code, company code, international standard name, etc.
    """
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
        return AbstractAliasNames(alias_name, alias_name_type_id, definition_organisation_id, effective_date_time,
                                  termination_date_time)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AliasName"] = from_union([from_str, from_none], self.alias_name)
        result["AliasNameTypeID"] = from_union([from_str, from_none], self.alias_name_type_id)
        result["DefinitionOrganisationID"] = from_union([from_str, from_none], self.definition_organisation_id)
        result["EffectiveDateTime"] = from_union([lambda x: x.isoformat(), from_none], self.effective_date_time)
        result["TerminationDateTime"] = from_union([lambda x: x.isoformat(), from_none], self.termination_date_time)
        return result


@dataclass
class UnitOfMeasureConfigurationData:
    """A UnitOfMeasure configuration allowing to associate preferred units and default units to
    specific UnitQuantity values. UnitQuantity provides the full list of units,
    UnitOfMeasureConfiguration scopes the lists to a domain's/app's/user's requirements.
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
    """The abbreviation or mnemonic for a reference type if defined. Example: WELL and WLBR."""
    code: Optional[str] = None
    """For reference values published and governed by OSDU: The date and time the record was
    committed into the OSDU member GitLab reference-values repository. The sole purpose of
    this date is to optimise the OSDU milestone upgrades. It allows the upgrade code to
    figure out whether or not the record must be PUT into reference value storage.
    """
    commit_date: Optional[datetime] = None
    """The list of configurations associating measurements or properties with preferred and
    default units.
    """
    configurations: Optional[List[Configuration]] = None
    """The text which describes a NAME TYPE in detail."""
    description: Optional[str] = None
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
    """The name of the entity instance."""
    name: Optional[str] = None
    """Alternative names, including historical, by which this entity instance is/has been known."""
    name_alias: Optional[List[AbstractAliasNames]] = None
    """Optional reference to a UnitOfMeasureConfiguration, from which the majority of
    definitions are derived.
    """
    parent_configuration_id: Optional[str] = None

    @staticmethod
    def from_dict(obj: Any) -> 'UnitOfMeasureConfigurationData':
        assert isinstance(obj, dict)
        attribution_authority = from_union([from_str, from_none], obj.get("AttributionAuthority"))
        attribution_publication = from_union([from_str, from_none], obj.get("AttributionPublication"))
        attribution_revision = from_union([from_str, from_none], obj.get("AttributionRevision"))
        code = from_union([from_str, from_none], obj.get("Code"))
        commit_date = from_union([from_datetime, from_none], obj.get("CommitDate"))
        configurations = from_union([lambda x: from_list(Configuration.from_dict, x), from_none],
                                    obj.get("Configurations"))
        description = from_union([from_str, from_none], obj.get("Description"))
        id = from_union([from_str, from_none], obj.get("ID"))
        inactive_indicator = from_union([from_bool, from_none], obj.get("InactiveIndicator"))
        name = from_union([from_str, from_none], obj.get("Name"))
        name_alias = from_union([lambda x: from_list(AbstractAliasNames.from_dict, x), from_none], obj.get("NameAlias"))
        parent_configuration_id = from_union([from_str, from_none], obj.get("ParentConfigurationID"))
        return UnitOfMeasureConfigurationData(attribution_authority, attribution_publication, attribution_revision,
                                              code, commit_date, configurations, description, id, inactive_indicator,
                                              name, name_alias, parent_configuration_id)

    def to_dict(self) -> dict:
        result: dict = {}
        result["AttributionAuthority"] = from_union([from_str, from_none], self.attribution_authority)
        result["AttributionPublication"] = from_union([from_str, from_none], self.attribution_publication)
        result["AttributionRevision"] = from_union([from_str, from_none], self.attribution_revision)
        result["Code"] = from_union([from_str, from_none], self.code)
        result["CommitDate"] = from_union([lambda x: x.isoformat(), from_none], self.commit_date)
        result["Configurations"] = from_union([lambda x: from_list(lambda x: to_class(Configuration, x), x), from_none],
                                              self.configurations)
        result["Description"] = from_union([from_str, from_none], self.description)
        result["ID"] = from_union([from_str, from_none], self.id)
        result["InactiveIndicator"] = from_union([from_bool, from_none], self.inactive_indicator)
        result["Name"] = from_union([from_str, from_none], self.name)
        result["NameAlias"] = from_union([lambda x: from_list(lambda x: to_class(AbstractAliasNames, x), x), from_none],
                                         self.name_alias)
        result["ParentConfigurationID"] = from_union([from_str, from_none], self.parent_configuration_id)
        return result


def unit_of_measure_configuration_data_from_dict(s: Any) -> UnitOfMeasureConfigurationData:
    return UnitOfMeasureConfigurationData.from_dict(s)


def unit_of_measure_configuration_data_to_dict(x: UnitOfMeasureConfigurationData) -> Any:
    return to_class(UnitOfMeasureConfigurationData, x)
