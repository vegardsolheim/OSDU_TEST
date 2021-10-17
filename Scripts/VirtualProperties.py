from Scripts.Constants import Constants
from Scripts.ProposalConstants import ProposalConstants as Pc
from Scripts.ProposalGeneratorConstants import ProposalGeneratorConstants as Pgc
from copy import deepcopy


class VirtualProperties(object):
    def __init__(self, v_properties: dict):
        self.virtual_properties = v_properties
        self.value_dict = {}
        self.headers = self.__extract_flattened_header_names()

    def get_headers(self) -> list:
        return self.headers

    def get_virtual_property_dictionary(self):
        return self.value_dict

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
            if cumulative_path and not cumulative_path[-1].endswith('[]'):
                cumulative_path[-1] += '[]'
            else:
                cumulative_path.append('[]')
            for v in value:
                VirtualProperties.__recursive_name_extraction(key, v, cumulative_path, headers, value_dict)
        else:
            name = '.'.join(cumulative_path)
            if name not in headers:
                headers.append(name)
            vs = value_dict[key].get(name, [])
            vs.append(value)
            value_dict[key][name] = vs