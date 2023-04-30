from copy import deepcopy
from typing import Union
from Scripts.Constants import Constants


class VirtualProperties(object):
    ARRAY = '[]'
    NESTED = '.'
    WPC_SPATIAL = [{Constants.PATH: 'data.SpatialArea'}, {Constants.PATH: 'data.SpatialPoint'}]
    MST_SPATIAL = [{Constants.PATH: 'data.SpatialLocation'}]
    DEFAULT_NAME = [{Constants.PATH: 'data.Name'}]
    NAME_EXCEPTIONS = {
        "osdu:wks:master-data--Agreement:1.0.0": "AgreementName",
        "osdu:wks:master-data--Basin:1.0.0": "BasinName",
        "osdu:wks:master-data--Field:1.0.0": "FieldName",
        "osdu:wks:master-data--GeoPoliticalEntity:1.0.0": "GeoPoliticalEntityName",
        "osdu:wks:master-data--Organisation:1.0.0": "OrganisationName",
        "osdu:wks:master-data--Play:1.0.0": "PlayName",
        "osdu:wks:master-data--Prospect:1.0.0": "ProspectName",
        "osdu:wks:master-data--Seismic2DInterpretationSet:1.0.0": "ProjectName",
        "osdu:wks:master-data--Seismic3DInterpretationSet:1.0.0": "ProjectName",
        "osdu:wks:master-data--SeismicAcquisitionSurvey:1.0.0": "ProjectName",
        "osdu:wks:master-data--SeismicProcessingProject:1.0.0": "ProjectName",
        "osdu:wks:master-data--Well:1.0.0": "FacilityName",
        "osdu:wks:master-data--Wellbore:1.0.0": "FacilityName"
    }

    def __init__(self, v_properties: dict):
        self.virtual_properties = v_properties
        self.value_dict = {}
        self.headers = self.__extract_flattened_header_names()

    def get_headers(self) -> list:
        return self.headers

    def get_virtual_property_dictionary(self):
        return self.value_dict

    def get_virtual_property_as_json(self):
        return self.virtual_properties

    @staticmethod
    def get_default_priority_from_schema(schema, what: str) -> list:
        try:
            array = schema.get(Constants.OSDU_VIRTUAL_PROPERTIES, {}).get(what, {}).get(
                Constants.VIRTUAL_PRIORITY, [])
            result = [
                element.get(Constants.PATH)
                for element in array
                if Constants.PATH in element
            ]
        except AttributeError:
            result = []
        return result

    def __extract_flattened_header_names(self):
        headers = ['Virtual Property Name']
        for key, value in self.virtual_properties.items():
            self.value_dict[key] = {}
            self.__recursive_name_extraction(key, value, [], headers, self.value_dict)
        return headers

    @staticmethod
    def default_virtual_properties(schema: dict) -> Union[dict, None]:
        kind = Constants.get_kind(schema)
        group_type = Constants.get_group_type(schema)
        if group_type in ['', Constants.CONTENT]:
            return None
        entity = Constants.get_entity_type(schema)
        vp_dict = {}
        spatial = None
        if group_type in [Constants.WP_GROUP_TYPE, Constants.WPC_GROUP_TYPE]:
            spatial = VirtualProperties.WPC_SPATIAL
        elif group_type == Constants.MASTER_DATA_GROUP_TYPE:
            if entity == 'Wellbore':
                spatial = [{Constants.PATH: 'data.ProjectedBottomHoleLocation'},
                           {Constants.PATH: 'data.GeographicBottomHoleLocation'},
                           {Constants.PATH: 'data.SpatialLocation'}]
            else:
                spatial = VirtualProperties.MST_SPATIAL
        if spatial:
            vp_dict[Constants.VIRTUAL_DEFAULT_LOCATION] = {Constants.TYPE: Constants.OBJECT,
                                                           Constants.VIRTUAL_PRIORITY: spatial}
        if kind in VirtualProperties.NAME_EXCEPTIONS:
            name_priorities = [{Constants.PATH: 'data.{}'.format(VirtualProperties.NAME_EXCEPTIONS[kind])}]
        else:
            name_priorities = VirtualProperties.DEFAULT_NAME
        vp_dict[Constants.VIRTUAL_DEFAULT_NAME] = {Constants.TYPE: Constants.STRING,
                                                   Constants.VIRTUAL_PRIORITY: name_priorities}
        vp = VirtualProperties(vp_dict)
        return vp.virtual_properties

    @staticmethod
    def __recursive_name_extraction(key: str, value, cumulative_path: list, headers: list, value_dict: dict):
        if isinstance(value, dict):
            for k, v in value.items():
                cn = deepcopy(cumulative_path)
                cn.append(k)
                VirtualProperties.__recursive_name_extraction(key, v, cn, headers, value_dict)
        elif isinstance(value, list):
            if cumulative_path and not cumulative_path[-1].endswith(VirtualProperties.ARRAY):
                cumulative_path[-1] += VirtualProperties.ARRAY
            else:
                cumulative_path.append(VirtualProperties.ARRAY)
            for v in value:
                VirtualProperties.__recursive_name_extraction(key, v, cumulative_path, headers, value_dict)
        else:
            name = VirtualProperties.NESTED.join(cumulative_path)
            if name not in headers:
                headers.append(name)
            vs = value_dict[key].get(name, [])
            vs.append(value)
            value_dict[key][name] = vs

    def set_headers_and_value_dict(self, headers: list, value_dict: dict):
        self.virtual_properties = {}
        for vpn, values in value_dict.items():
            if vpn is None:
                continue
            vps = {}
            for k_dot, value in values.items():
                if VirtualProperties.ARRAY in k_dot:
                    VirtualProperties.__add_array_structure(vps, k_dot, value.split('|'))
                else:
                    VirtualProperties.__add_nested_value(vps, k_dot, value)
            self.virtual_properties[vpn] = vps

    @staticmethod
    def __add_nested_value(result: dict, key: str, value):
        r = result
        k = key
        if '.' in key:
            for ky in key.split('.')[:-1]:
                if ky not in r:
                    r[ky] = {}
                r = r[ky]
            k = key.split('.')[-1]
        r[k] = value

    @staticmethod
    def __add_array_structure(result: dict, key: str, values: list):
        parts = key.split(f'{VirtualProperties.ARRAY}.')
        part = parts[0]
        if len(parts) > 1:
            part1 = parts[1]
        else:
            result[key.replace(VirtualProperties.ARRAY, '')] = values  # simple case
            return
        if '.' in part:
            part, result = VirtualProperties.__create_nested_structure(part, result)
        elif part not in result:
            result[part] = []
        if len(result[part]) != len(values):
            for _ in values:
                result[part].append(dict())
        for i, val in enumerate(values):
            VirtualProperties.__add_nested_value(result[part][i], part1, val)

    @staticmethod
    def __create_nested_structure(part, result):
        d_parts = part.split('.')
        for d_part in d_parts[:-1]:
            if d_part not in result:
                result[d_part] = {}
            result = result[d_part]
        if d_parts[-1] not in result:
            result[d_parts[-1]] = []
        part = d_parts[-1]
        return part, result
