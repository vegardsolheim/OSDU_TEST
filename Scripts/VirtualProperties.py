from copy import deepcopy
from typing import Union

class VirtualProperties(object):
    ARRAY = '[]'
    NESTED = '.'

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

    def __extract_flattened_header_names(self):
        headers = ['Virtual Property Name']
        for key, value in self.virtual_properties.items():
            self.value_dict[key] = {}
            self.__recursive_name_extraction(key, value, [], headers, self.value_dict)
        return headers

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
            for ky in key.split('.')[0:-1]:
                if ky not in r:
                    r[ky] = {}
                r = r[ky]
            k = key.split('.')[-1]
        r[k] = value

    @staticmethod
    def __add_array_structure(result: dict, key: str, values: list):
        parts = key.split(VirtualProperties.ARRAY + '.')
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
        for d_part in d_parts[0:-1]:
            if d_part not in result:
                result[d_part] = {}
            result = result[d_part]
        if d_parts[-1] not in result:
            result[d_parts[-1]] = []
        part = d_parts[-1]
        return part, result
