"""
The EsriWktDynamicGenerator.py class is used for dynamically generating the WKT for the persistent reference string
for custom CRS and CT by substitution of OGC WKT GeoRepository output returned by a GeoRepository API.
It is an independent simple implementation for a subset of methods. This class will be integrated with the
EpsgManifestGenerator.py class for generating the Esri Wkt for the persistent reference string where there is
no lookup found for a given CRS or CT code. It's also possible for the user to force the EpsgManifestGenerator
to dynamically generate Esri WKT for every CRS and CT by adding the "-dynamicWKT" as an argument when
calling the script. No look up tables will be used, and the Esri WKT will be based on the definitions from the
GeoRepository API.
"""



import re
import requests
import json
from pyproj import CRS, Transformer
import pyproj
import pandas as pd
from collections import OrderedDict
from itertools import chain
from EPSG import PersistableReference as PR
import numpy as np
from decimal import Decimal
from dataclasses import dataclass
from typing import Literal, Tuple, List, Union, Dict
import os
import logging

pyproj.network.set_network_enabled(active=True)

# Create a logger instance
logger = logging.getLogger("EpsgManifestGenerator")

# Number of significant digits to use in ESRI WKT for transformation parameters to prevent excessive precision (ex: -0.0274483999994601)
TRANS_PARAM_SIG_FIGS = 9

@dataclass
class GEOGTRAN:
    geogtran_name: str
    src_geogcs_wkt: str
    trg_geogcs_wkt: str
    method: str
    parameters: dict
    operationaccuracy : float
    authority:str
    code: int


@dataclass
class VTRAN:
    vtran_name: str
    geogcs_wkt: str
    src_vertcs_wkt: str
    trg_vertcs_wkt: str
    vtmethod: str
    parameters: dict
    operationaccuracy : float
    authority:str
    code: int


esri_vt_params_name_dict = {"9616": [
    "Vertical_Offset"
    ]}


@dataclass
class UnitConverter:
    """
    Class to convert units to ESRI compliant units (meters, arcseconds, ppm).

    """
    TRANSLATION_UNITS = {
        'metre': 1,
        'foot': 0.3048,
        'US survey foot': 0.304800609601219,
        'micrometre': 1e-6,
        'millimetre': 1e-3,
        'centimetre': 1e-2,
        'decimetre': 1e-1,
        'kilometre': 1e3,
        'yard': 0.9144,
        'inch': 0.0254
    }

    ROTATION_UNITS = {
        'degree': 3600,
        'grad': 3240,   # 360/400 *3600
        'radian': 648000/Decimal(np.pi), # 180/np.pi *3600
        'arc-minute': 60,
        'arc-second': 1,
        'milliarc-second': 1e-3,
        'microradian': 648000/(Decimal(np.pi) *Decimal(1e6)), # 1e-6 * 180/np.pi * 3600
    }

    SCALE_UNITS = {
        'parts per million': 1,
        'parts per billion': 1e-3,
    }

    def convert(self, value: float, unit_info: Union[str, Dict], to_unit_type: str) -> float:
        """
        Convert a value from one unit to another according to the type of transformation parameter.

        Parameters:
        -----------
        value: The value to convert.
        unit_info: The unit of the input value or its conversion factor.
        to_unit_type: The type of the transformation parameter (translation, rotation, scale).

        Returns:
        --------
        The value converted to the target unit.
        """
        if isinstance(unit_info, str):
            unit_info = {'name': unit_info, 'conversion_factor': 1.0}

        if to_unit_type == 'translation':
            factor = self.TRANSLATION_UNITS.get(unit_info['name'].lower())
        elif to_unit_type == 'rotation':
            factor = self.ROTATION_UNITS.get(unit_info['name'].lower())
        elif to_unit_type == 'scale':
            factor = self.SCALE_UNITS.get(unit_info['name'].lower())
        else:
            raise ValueError(f"Unknown unit type: {to_unit_type}")

        converted_value = self.round_to_sig_digi(Decimal(value) * Decimal(factor))
        return float(converted_value)

    @staticmethod
    def round_to_sig_digi(value: float, sig_figs: int = 15) -> float:
        """
        Rounds a value to a specified number of significant figures.

        Parameters:
        -----------
        value: The value to round.
        sig_figs: The number of significant figures to round to.

        """
        if value == 0:
            return 0
        else:
            return round(value, -int(np.floor(np.log10(abs(value))) - (sig_figs - 1)))



class GeogTran:
    """
    Class ESRI WKT geogtran
    """
    ESRI_DEFAULT_DB_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "ESRI"))
    METHOD_JSON = os.path.join(ESRI_DEFAULT_DB_DIR, "pe_list_method.json")
    VTMETHOD_JSON = os.path.join(ESRI_DEFAULT_DB_DIR, "pe_list_vtmethod.json")
    VTTRAN_JSON = os.path.join(ESRI_DEFAULT_DB_DIR, "pe_list_verttran.json")
    GEOGCS_FILE_PATH = os.path.join(ESRI_DEFAULT_DB_DIR, "pe_list_geogcs.json")
    GEOGTRAN_DICT = os.path.join(ESRI_DEFAULT_DB_DIR, "pe_list_geogtran.json")
    PARAMETER_MAPPING_DICT = os.path.join(ESRI_DEFAULT_DB_DIR, 'geogtran_method_parameter_names.json')
    VT_METHOD_MAPPING_DICT = os.path.join(ESRI_DEFAULT_DB_DIR, 'vt_method_mapper.json')
    UNSUPPORTED_GEOGTRAN_METHODS = [1053, 1054, 1055, 1056, 1057, 1058, 1138] # "Time-dependent transformations" and TIN based transformations (1138)
    # CRS_TO_MODIFY = ['EPSG:4807', "EPSG:4275"] # NTF (Paris) and NTF
    CRS_TO_MODIFY = [] # if generated wkt needs to be replaced by wkt from ESRI PE catalog


    def __init__(self, ct_wkt2: str):
        self.ct_wkt2 = ct_wkt2
        self.is_vertical_ct = True if 'VERTCRS' in ct_wkt2 else False
        self.is_grid_ct = True if 'PARAMETERFILE' in self.ct_wkt2 else False
        if 'ENGCRS' in ct_wkt2:
            raise ValueError("Engineering transformations are not supported by ESRI!")
        self.ct_obj = self.get_ct_obj_from_wkt(ct_wkt2)
        if self.ct_obj is None:
            return None
        self.ct_dict = self.get_proj_ct_json_dict()
        self.check_if_geogtran_method_is_supported()
        self.__esri_pe_geogtran_lst = self.open_as_json_as_lst_of_dict(GeogTran.GEOGTRAN_DICT)["GeographicTransformations"]

        self.src_crs_wkt2 = self.get_source_crs_wkt()
        self.trg_crs_wkt2 = self.get_target_crs_wkt()


        # Extract ESRI WKT and the authority code for the source and target crs of the transform
        self.src_crs_authcode = self.get_crs_authcode(self.src_crs_wkt2)
        self.trg_crs_authcode = self.get_crs_authcode(self.trg_crs_wkt2)

        self.src_crs_esri_wkt = self.get_crs_esri_wkt(self.src_crs_wkt2, self.src_crs_authcode)
        self.trg_crs_esri_wkt = self.get_crs_esri_wkt(self.trg_crs_wkt2, self.trg_crs_authcode)

        self.ct_auth = self.get_tranformation_auth()
        self.ct_code = self.get_tranformation_code()
        self.ct_accuracy = self.get_tranformation_accuracy()
        self.ct_name_esri = self.get_transformation_name_esri()

        # Transformation
        self.ct_method_name, self.ct_method_code = self.get_ct_method_name_and_code()

        self.parameters = OrderedDict()
        self.get_transformation_parameters()


        if self.is_vertical_ct:
            self.vtran = VTRAN(vtran_name=self.ct_name_esri,
                               geogcs_wkt=self.__geod_3d_to_geod_2d(self.src_crs_wkt2) if self.ct_method_name != "Vertical_Offset" else None,
                               src_vertcs_wkt=self.__generate_esri_wkt_for_src_vcrs() if self.ct_method_name != "Vertical_Offset" else self.src_crs_esri_wkt,
                               trg_vertcs_wkt=self.trg_crs_esri_wkt,
                               vtmethod=self.ct_method_name,
                               parameters=self.parameters,
                               operationaccuracy=self.ct_accuracy,
                               authority=self.ct_auth,
                               code=self.ct_code
                               )
        else:

            self.geogtran = GEOGTRAN(geogtran_name=self.ct_name_esri,
                                    src_geogcs_wkt=self.src_crs_esri_wkt,
                                    trg_geogcs_wkt=self.trg_crs_esri_wkt,
                                    method=self.ct_method_name,
                                    parameters=self.parameters,
                                    operationaccuracy=self.ct_accuracy,
                                    authority=self.ct_auth,
                                    code=self.ct_code
                                    )


    def check_if_geogtran_method_is_supported(self):
        """Checks if the transformation method is supported."""
        method = self.ct_dict.get("method")
        if method is not None:
            method_code = method.get("id", {}).get("code")
            if method_code is not None and method_code in GeogTran.UNSUPPORTED_GEOGTRAN_METHODS:
                raise ValueError(f"Unsupported transformation method: {method_code}")

    def replace_ellipsoid_inverse_flattening(esri_wkt: str, new_inv_flattening: float) -> str:
        """
        Replace the inverse flattening of an ellipsoid in the ESRI WKT string.
        """
        pattern = re.compile(r'(SPHEROID\["[^"]+",\d+\.\d+),\d+\.\d+(\])')
        replacement = r'\g<1>,' + str(new_inv_flattening) + r'\2'
        updated_wkt = re.sub(pattern, replacement, esri_wkt)
        return updated_wkt

    def replace_prime_meridian(esri_wkt: str, new_prime_meridian: float) -> str:
        """
        Replace the prime meridian value in the ESRI WKT string with a new input value.
        """
        pattern = re.compile(r'(PRIMEM\["[^"]+",)\d+\.\d+')
        replacement = r'\g<1>' + str(new_prime_meridian)
        updated_wkt = re.sub(pattern, replacement, esri_wkt)
        return updated_wkt

    def get_ct_obj_from_wkt(self, ct_wkt) -> Transformer:
        return Transformer.from_pipeline(ct_wkt)
            
    def get_proj_ct_json_dict(self) -> Dict:
        return self.ct_obj.to_json_dict()
    
    @staticmethod
    def get_authcode_from_ct_wkt2(ct_wkt2: str) -> str:
        match = re.search(r'\["([^"]+)",(\d+)\]', ct_wkt2.split("ID")[-1])
        return f"{match.group(1)}:{match.group(2)}" if match else None

    def get_transformation_name_esri(self):
        """
        If a EPSG defined transformation, extract the ESRI name
        of the transformation from the ESRI PE database.
        """
        if "EPSG" in self.ct_auth and 'VERTCRS' not in self.ct_wkt2:
            ct = self.fetch_a_dict_based_on_key_value_from_list("latestWkid", int(self.ct_code), self.__esri_pe_geogtran_lst)
            if not ct:
                raise ValueError(f"No transformation found for code: {self.ct_code} in ESRI PE database!")
            ct_name = ct['name']
        elif "EPSG" in self.ct_auth and 'VERTCRS' in self.ct_wkt2:
            ct_lst = self.open_as_json_as_lst_of_dict(GeogTran.VTTRAN_JSON)["VerticalTransformations"]
            ct = self.fetch_a_dict_based_on_key_value_from_list("latestWkid", int(self.ct_code), ct_lst)
            if not ct:
                raise ValueError(f"No transformation found for code: {self.ct_code} in ESRI PE database!")
            ct_name = ct["name"]
        else:
            ct_name = self.ct_dict["name"]
        return ct_name

    def get_tranformation_auth(self):
        return f"{self.ct_dict['id']['authority']}"

    def get_tranformation_code(self):
        return f"{self.ct_dict['id']['code']}"

    def get_tranformation_accuracy(self):
        return float(self.ct_dict['accuracy'])

    def get_source_crs_wkt(self) -> str:
        """
        Extracts the SOURCECRS part from the WKT string.
        """
        source_crs_pattern = r"SOURCECRS\[(.*?)\],\s*TARGETCRS"
        match = re.search(source_crs_pattern, self.ct_wkt2, re.DOTALL)
        if match:
            return match.group(1).strip()
        else:
            raise ValueError("SOURCECRS not found in WKT string")

    def get_target_crs_wkt(self) -> str:
        """
        Extracts the TARGETCRS part from the WKT string.
        """
        target_crs_pattern = r"TARGETCRS\[(.*?)\],\s*(METHOD|PARAMETER)"
        match = re.search(target_crs_pattern, self.ct_wkt2, re.DOTALL)
        if match:
            return match.group(1).strip()
        else:
            raise ValueError("TARGETCRS not found in WKT string")

    def get_crs_authcode(self, crs_wkt2: str) -> str:
        """Get the authority code for the CRS"""
        crs_obj = CRS.from_wkt(crs_wkt2)
        crs_id = crs_obj.to_json_dict()['id']
        return f"{crs_id['authority']}:{crs_id['code']}"

    @staticmethod
    def replace_geogcs_name(ogc_wkt2: str, esri_wkt: str) -> str:
        """
        Extracts the GEOGCRS from the OGC WKT 2 string and replaces the
        corresponding names in the ESRI WKT string.

        Parameters:
        -----------
        ogc_wkt2: The OGC WKT 2 string to extract names from.
        esri_wkt: The ESRI WKT string to replace names in.
        """
        # Extract the GEOGCRS from the OGC WKT 2 string
        geogcrs_name_match = re.search(r'GEOGCRS\["([^"]+)"', ogc_wkt2)

        if geogcrs_name_match:
            geogcrs_name = geogcrs_name_match.group(1)
            esri_wkt = re.sub(r'GEOGCS\["GCS_[^"]+"', f'GEOGCS["{geogcrs_name}"', esri_wkt)

        return esri_wkt

    @staticmethod
    def replace_datum_name(ogc_wkt2: str, esri_wkt: str) -> str:
        """
        Extracts the DATUM from the OGC WKT 2 string and replaces the
        corresponding names in the ESRI WKT string.

        Parameters:
        -----------
        ogc_wkt2: The OGC WKT 2 string to extract names from.
        esri_wkt: The ESRI WKT string to replace names in.
        """
        # Extract the DATUM from the OGC WKT 2 string
        datum_name_match = re.search(r'DATUM\["([^"]+)"', ogc_wkt2)

        if datum_name_match:
            datum_name = datum_name_match.group(1)
            esri_wkt = re.sub(r'DATUM\["D_[^"]+"', f'DATUM["{datum_name}"', esri_wkt)

        return esri_wkt

    def preserve_name_of_custom_geogcs_and_datums(self, crs_obj: pyproj.CRS, crs_wkt2:str, esri_wkt: str) -> str:
        """
        Strips the "GCS_" and "D_" prefixes from the ESRI WKT of custom geographic CRSs and datums.

        Ex: "GCS_ST_ITRF2008_2013_8_G1200002" → "ST_ITRF2008_2013_8_G1200002"
            "D_ST_ITRF2008_2013_8_D1300002"   → "ST_ITRF2008_2013_8_D1300002"
        """
        if crs_obj.to_json_dict()["id"]["authority"].upper() != "EPSG":
            # esri_wkt = re.sub(r'GEOGCS\["GCS_(.*?)"', r'GEOGCS["\1"', esri_wkt)
            esri_wkt = self.replace_geogcs_name(crs_wkt2, esri_wkt)
        if crs_obj.datum.to_json_dict()["id"]["authority"].upper() != "EPSG":
            # esri_wkt = re.sub(r'DATUM\["D_(.*?)"', r'DATUM["\1"', esri_wkt)
            esri_wkt = self.replace_datum_name(crs_wkt2, esri_wkt)
        return esri_wkt

    def get_crs_esri_wkt(self, crs_wkt2: str, crs_authcode) -> str:
        """Get the ESRI WKT and authority code for the CRS"""
        crs_obj = CRS.from_wkt(crs_wkt2)
        if crs_obj.is_geocentric:
            raise ValueError("Geocentric CRSs are not supported by ESRI!")

        esri_wkt = crs_obj.to_wkt(version="WKT1_ESRI")
        esri_wkt = self.preserve_name_of_custom_geogcs_and_datums(crs_obj, crs_wkt2, esri_wkt)

        if not esri_wkt:
            logger.warning("ESRI WKT is None for %s!", crs_authcode)

        # Replace the PROJ name with the name from ESRI PE
        esri_wkt = self.replace_geogcs_name_with_PE_name(esri_wkt, crs_authcode)

        return esri_wkt

    def __get_gridfile_from_esri_pe_wkt(self) -> str:
        """
        Extract the ESRI name of the grid file from the ESRI WKT defined in
        the ESRI PE catalog.
        """
        ct_code = self.ct_dict['id']['code']
        ct_wkt = self.fetch_a_dict_based_on_key_value_from_list("latestWkid",ct_code, self.__esri_pe_geogtran_lst)["wkt"]
        if ct_wkt:
            grid_filename = self.extract_transformation_parameters(ct_wkt)[self.ct_method_name]

        else:
            raise ValueError(f"No tranfromation found for code: {ct_code}")
        return grid_filename

    def __get_vtgridfile_from_esri_pe_wkt(self) -> str:
        """
        Extract the ESRI name of the grid file from the ESRI WKT defined in
        the ESRI PE catalog.
        """
        ct_lst = self.open_as_json_as_lst_of_dict(GeogTran.VTTRAN_JSON)["VerticalTransformations"]
        ct_code = self.ct_dict['id']['code']
        ct_wkt = self.fetch_a_dict_based_on_key_value_from_list("latestWkid",ct_code, ct_lst)["wkt"]
        if ct_wkt:
            grid_filename = self.extract_transformation_parameters(ct_wkt, 'VTMETHOD')[self.ct_method_name]

        else:
            raise ValueError(f"No tranfromation found for code: {ct_code}")
        return grid_filename

    def __remove_pattern_from_esri_wkt(self, esri_wkt: str, pattern: str) -> str:
        """
        Removes a pattern from an ESRI WKT string.
        """
        return re.sub(pattern, '', esri_wkt)

    def __geod_3d_to_geod_2d(self, crs_wkt):
        crs_obj = CRS.from_wkt(crs_wkt)
        if crs_obj.is_geographic:
            return crs_obj.to_2d().to_wkt(version="WKT1_ESRI")

    def __generate_esri_wkt_for_src_vcrs(self):
        """
        Generates the ESRI WKT for the source vertical coordinate reference system (VERTCS)
        by processing the self.src_crs_esri_wkt string.
        """
        # Remove the LINUNIT parameter regardless of its content
        linunit_pattern = r',\s*LINUNIT\[.*?\]'
        src_vcrs_wkt = self.__remove_pattern_from_esri_wkt(self.src_crs_esri_wkt, linunit_pattern)

        # Remove the _3D suffix from the VERTCS name
        vertcs_name_pattern = r'GEOGCS\["(.*?)_3D"'
        match = re.search(vertcs_name_pattern, src_vcrs_wkt)
        if match:
            vertcs_name = match.group(1)
            src_vcrs_wkt = re.sub(vertcs_name_pattern, f'GEOGCS["{vertcs_name}"', src_vcrs_wkt)

        # Extract axis info and spheroid info
        axis_info = self.__extract_axis_info()
        spheroid_info = self.extract_spheroid_info_from_esri_wkt(self.src_crs_esri_wkt)

        # Construct the VERTCS part
        direction = "1.0" if axis_info.get('direction').lower() == 'up' else "-1.0"
        unit = axis_info['unit'].capitalize() if axis_info.get('unit') else "Meter"
        if spheroid_info:
            spheroid_name = spheroid_info['name']
            semi_major_axis = spheroid_info['semi_major_axis']
            inverse_flattening = spheroid_info['inverse_flattening']
            src_vertcs_wkt = f'VERTCS["{vertcs_name}",DATUM["D_{vertcs_name}",SPHEROID["{spheroid_name}",{semi_major_axis},{inverse_flattening}]],PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",{direction}],UNIT["{unit}",1.0]]'

        else:
            src_vertcs_wkt = f'VERTCS["{vertcs_name}",DATUM["D_{vertcs_name}"]],PARAMETER["Vertical_Shift",0.0],PARAMETER["Direction",{direction}],UNIT["{unit}",1.0]]'

        return src_vertcs_wkt

    @staticmethod
    def extract_spheroid_info_from_esri_wkt(esri_wkt: str) -> dict:
        """
        Extracts the spheroid information from an ESRI WKT string.

        Parameters:
        -----------
        esri_wkt: The ESRI WKT string from which to extract the spheroid information.

        Returns:
        --------
        A dictionary containing the spheroid name, semi-major axis, and inverse flattening.
        """
        spheroid_pattern = r'SPHEROID\["([^"]+)",(\d+\.?\d*),(\d+\.?\d*)\]'
        match = re.search(spheroid_pattern, esri_wkt)
        if match:
            spheroid_name, semi_major_axis, inverse_flattening = match.groups()
            return {
                "name": spheroid_name,
                "semi_major_axis": float(semi_major_axis),
                "inverse_flattening": float(inverse_flattening)
            }
        return

    def __extract_axis_info(self):
        """
        Extracts the axis orientation and unit from self.ct_dict.
        """
        axis_info = {}
        for axis in self.ct_dict["source_crs"]['coordinate_system']['axis']:
            if 'height' in axis['name'].lower() or 'elevation' in axis['name'].lower():
                axis_info['direction'] = axis['direction']
                axis_info['unit'] = axis['unit']
                break
        return axis_info

    def extract_transformation_parameters(self, wkt, method_type: Literal['METHOD', "VTMETHOD"] = "METHOD") -> Dict:
        method_pattern = fr"{method_type}\[\"([^\"]+)\"\]"
        method_match = re.search(method_pattern, wkt)
        if not method_match:
            raise ValueError(f"{method_type} not found in WKT string")

        method_name = method_match.group(1)
        parameters_start = method_match.end()
        parameters_pattern = r"PARAMETER\[\"([^\"]+)\",\s*([^\]]+)\]"
        parameters_matches = re.finditer(parameters_pattern, wkt[parameters_start:])

        # Create a dictionary with parameter names as keys and their values as values
        parameters = {match.group(1): float(match.group(2)) for match in parameters_matches}
        return {method_name: parameters}


    def get_transformation_parameters(self):
        esri_params_name_dict = self.open_as_json_as_lst_of_dict(GeogTran.PARAMETER_MAPPING_DICT)
        if self.ct_method_name == "Longitude_Rotation":
            self.get_longitude_rotation_param_in_deg()
        elif not self.is_grid_ct and not self.is_vertical_ct:
            # param_list = self.get_parameters_from_proj4()
            param_list = self.get_parameters_from_transformer_obj()
            if len(esri_params_name_dict[self.ct_method_code]) != len(param_list):
                raise ValueError("The number of parameters does not match!")
            for idx, param in enumerate(esri_params_name_dict[self.ct_method_code]):
                self.parameters[param] = param_list[idx]
        elif self.is_grid_ct and not self.is_vertical_ct:
            self.parameters['gridfile'] = self.__get_gridfile_from_esri_pe_wkt()
        elif  self.is_grid_ct and self.is_vertical_ct:
            self.parameters['gridfile'] = self.__get_vtgridfile_from_esri_pe_wkt()
        else:
            self.get_parameters_from_vtran_obj()

    def get_longitude_rotation_param_in_deg(self):
        """
        Extract the Longitude_Rotation parameter from
        the transformation object and convert to degrees.
        """
        grad_to_deg_scaling = 0.9
        rot_value = self.ct_dict['parameters'][0]['value']
        rot_value_deg = UnitConverter.round_to_sig_digi(float(Decimal(rot_value) * Decimal(grad_to_deg_scaling)))
        self.parameters['Longitude_Offset'] = rot_value_deg

    def get_parameters_from_vtran_obj(self):
        """
        Extract the transformation parameters from the VTRAN object
        and converts to meters if necessary.
        """
        if self.ct_method_name == "Vertical_Offset":
            method_name = esri_vt_params_name_dict[str(self.ct_method_code)][0]
            param = self.ct_dict["parameters"][0]['value']
            if isinstance(self.ct_dict["parameters"][0].get("unit"), dict):
                unit_to_meter_factor = self.ct_dict["parameters"][0]['unit']["conversion_factor"]
                # param = self.__round_to_sig_fig(param * unit_to_meter_factor)
                param = UnitConverter.round_to_sig_digi(param * unit_to_meter_factor)
            self.parameters[method_name] = param

    def units_are_esri_compliant(self) -> bool:
        """
        Checks if the units of the transformation parameters are compliant with ESRI standards.

        Returns:
        --------
        True if all units are "metre", "arc-second", and "parts per million", otherwise False.
        """
        # Define the expected units for each parameter type
        expected_units = {
            'translation': 'metre',
            'rotation': 'arc-second',
            'scale': 'parts per million'
        }
        # Check if all units are as expected
        for param in self.ct_dict['parameters']:
            unit_name = param['unit'] if isinstance(param['unit'], str) else param['unit']['name']
            if 'translation' in param['name'].lower() and unit_name != expected_units['translation']:
                return False
            elif 'rotation' in param['name'].lower() and unit_name != expected_units['rotation']:
                return False
            elif 'scale' in param['name'].lower() and unit_name != expected_units['scale']:
                return False
        return True

    @staticmethod
    def __get_param_type(param: Dict) -> str:
        param_name = param['name'].lower()
        if 'translation' in param_name or 'ordinate' in param_name:
            return 'translation'
        elif 'rotation' in param_name:
            return 'rotation'
        elif 'scale' in param_name:
            return 'scale'
        else:
            raise ValueError(f"Parameter type not recognized for parameter '{param['name']}'.")

    def __convert_units_to_esri(self):
        """
        Converts the units of the transformation parameters to ESRI compliant units (meters, arcseconds, ppm).
        """
        unit_converter = UnitConverter()
        for param in self.ct_dict['parameters']:
            param_name = self.__get_param_type(param)
            if 'translation' in param_name:
                param['value'] = unit_converter.convert(param['value'], param['unit'], 'translation')
            elif 'rotation' in param_name:
                param['value'] = unit_converter.convert(param['value'], param['unit'], 'rotation')
            elif 'scale' in param_name:
                param['value'] = unit_converter.convert(param['value'], param['unit'], 'scale')

    def get_parameters_from_transformer_obj(self) -> list:
        """
        Extracts the transformation parameter values from self.ct_dict if the units are
        compliant with ESRI standards and the transformation metthod is either:
        - Geocentric translations (geog2D domain) (EPSG: 9603)
        - Position Vector transformation (geog2D domain) (EPSG: 9606)
        - Coordinate Frame rotation (geog2D domain) (EPSG: 9607)

        Otherwise, it extracts the parameters from the Proj4 string
        where the parameters are in meters, arcseconds, and ppm.

        Note:
        -----
        Not using the Proj4 string for extracting parameters because PROJ is
        converting the units to meter, arcseconds, and ppm automatically regardless of the input units
        already being in these units. These often leeds to a lot of decimal places in the parameters due to the conversion.

        Returns:
        --------
        A list of the transformation parameter values, preserving the order they appear in self.ct_dict.
        """
        method_id = self.ct_dict['method']['id']['code']
        if method_id in [9603, 9606, 9607] and self.units_are_esri_compliant():
            return [float(param['value']) for param in self.ct_dict['parameters']]
        else:
            self.__convert_units_to_esri()
            return [float(param['value']) for param in self.ct_dict['parameters']]

    def extract_helmert_parameters_from_proj4(self, proj4_str: str) -> list:
        """
        Extracts the Helmert or Molodensky-Badekas transformation parameter values from a Proj4 string.
        The reason for doing this is that the `to_proj4` method is converting
        the units to meter, arcseconds, and ppm automatically.

        Parameters:
        -----------
        proj4_str: The Proj4 string containing the transformation pipeline.

        Returns:
        --------
        A list of the transformation parameter values,
        preserving the order they appear in the Proj4 string.
        """
        # Search for the Helmert or Molodensky-Badekas transformation step in the Proj4 string
        transformation_pattern = r'\+proj=(helmert|molobadekas)\s+(.*?)\s+\+step'
        match = re.search(transformation_pattern, proj4_str, re.DOTALL)
        if not match and '+proj=noop' in proj4_str:
            return self.get_transformation_parameters_from_ct_obj()
        elif not match:
            raise ValueError("Transformation step not found in Proj4 string")

        # Extract the parameters from the transformation step
        transformation_params_str = match.group(2)
        params_pattern = r'\+[a-z_]+=([+-]?\d+\.?\d*)'
        params_matches = re.findall(params_pattern, transformation_params_str)

        # Create a list of parameter values
        # parameters = [self.__round_to_sig_fig(float(value)) for value in params_matches]
        parameters = [UnitConverter.round_to_sig_digi(float(value)) for value in params_matches]

        return parameters

    def get_transformation_parameters_from_ct_obj(self) -> list:
        """
        Extracts the transformation parameter values from self.ct_dict and puts them into a list.

        Returns:
        --------
        A list of the transformation parameter values, preserving the order they appear in self.ct_dict.
        """
        parameters = self.ct_dict.get('parameters', [])
        return [param.get('value') for param in parameters]

    def open_as_json_as_lst_of_dict(self, json_file_path: str) -> List[Dict]:
        with open(json_file_path, "r", encoding='utf-8') as fid:
            list_of_dict = json.load(fid)
        return list_of_dict

    @staticmethod
    def find_indices_of_attribute(esri_wkt, attribute_name):
        """
        Function that loops through the input string and finds the
        start index and end index of a defined attribute in the WKT-string. Ex: "GEOGCS"
        The function keeps track of the nested brackets to ensure that it finds
        the correct "]]" that closes the defined attribute. This function finds all indices for every occurency of attribute_name

        Parameters
        ----------
        trans_ogc_wkt_str : The transformation WKT-string in the OGC dialect
        attribute_name : The attribute to find the indexes for (ex:"GEOGCS")

        Returns
        -------
        indices = A list of tuples containing start and stop index for every occurency of attribute name
        """
        indices = []
        start_index = esri_wkt.find(f"{attribute_name}[")
        while start_index != -1:
            stack = [] # list for keeping track of the nested brackets
            for i, char in enumerate(esri_wkt[start_index:]):
                if char == "[":
                    stack.append(char)
                elif char == "]":
                    stack.pop()
                    if not stack:
                        end_index = start_index + i + 1
                        indices.append((start_index, end_index))
                        break
            start_index = esri_wkt.find(f"{attribute_name}[", end_index)
        return indices

    def get_ct_method_name_and_code(self) -> Tuple[str, str]:
        """Get EPSG code of transformations method"""
        method_dict = self.ct_dict.get("method")
        method_id = method_dict.get("id")
        method_code = method_id['code']
        if 'VERTCRS' in self.src_crs_wkt2 or 'VERTCRS' in self.trg_crs_wkt2:
            vtmethod_dict = self.open_as_json_as_lst_of_dict(GeogTran.VT_METHOD_MAPPING_DICT)
            return vtmethod_dict[str(method_code)], method_code
        else:
            esri_pe_dict_geogtran = self.open_as_json_as_lst_of_dict(GeogTran.METHOD_JSON)['GeographicTransformationMethods']
        geog_method_dict = GeogTran.fetch_a_dict_based_on_key_value_from_list("latestWkid", method_code, esri_pe_dict_geogtran)
        return geog_method_dict["name"], str(geog_method_dict["latestWkid"])
    
    def replace_proj_wkt_with_esri_wkt(self) -> str:
        """Replaces the ESRI WKT generated by PROJ with the WKT from ESRI PE"""
        esri_wkt = self.fetch_a_dict_based_on_key_value_from_list("latestWkid", int(self.ct_code), self.__esri_pe_geogtran_lst)["wkt"]
        return esri_wkt

    @staticmethod
    def fetch_a_dict_based_on_key_value_from_list(key_to_find:str, value_to_match:Union[str, int], list_of_dict:list):
        """Get a dict from a list of dicts based on key and value"""
        return next((d for d in list_of_dict if d.get(key_to_find) == value_to_match), None)

    @staticmethod
    def map_transformation_method_to_esri_id(value_to_match, esri_id:Literal["wkid","latestWkid","macro"]="latestWkid"):
        """Map transformation method to ESRI ID"""
        pe_list_method = os.path.join(GeogTran.ESRI_DEFAULT_DB_DIR, "pe_list_method.json")
        with open(pe_list_method, "r", encoding='utf-8') as fid:
            list_of_dict = json.load(fid)["GeographicTransformationMethods"]
        return GeogTran.fetch_a_dict_based_on_key_value_from_list('name', value_to_match, list_of_dict)[esri_id]

    def replace_geogcs_name_with_PE_name(self, esri_crs_wkt:str, crs_authcode:str) -> str:
        """
        Pyproj/PROJ adds "GCS_" in front of all geographic CRS, even if they dont have this prefix in
        the ESRI projection engine. This method is replacing the PROJ name with the name given in ESRI PE.
        """
        try:
            with open(GeogTran.GEOGCS_FILE_PATH, encoding='utf-8') as fid:
                esri_pe_dict = json.load(fid)['GeographicCoordinateSystems']
            crs_auth, crs_code = crs_authcode.split(":")
            esri_pe_dict_names = {str(esri_pe_dict[i]['wkid']): esri_pe_dict[i]['name'] for i in range(len(esri_pe_dict))}
            esri_name = esri_pe_dict_names[crs_code]
            name_match = re.search(r'GEOGCS\["([^"]+)"', esri_crs_wkt)
            if name_match:
                proj_name = name_match.group(1)
                esri_crs_wkt = esri_crs_wkt.replace(proj_name, esri_name)
                if proj_name!=esri_name:
                    logger.info("The PROJ name of %s is replaced with name from ESRI PE (%s -> %s) for crs %s:%s ", crs_authcode, proj_name, esri_name, crs_auth, crs_code)
                elif proj_name!=esri_name:
                    logger.info("The PROJ name of EPSG:%s is replaced with name from ESRI PE (%s -> %s) for transformation %s:%s ",crs_code, proj_name, esri_name, crs_auth, crs_code)
                return esri_crs_wkt
        except:
            return esri_crs_wkt

    def generate_esri_wkt_for_ct(self) -> str:
        """
        Generates the ESRI WKT string for the coordinate transformation.
        """
        if self.ct_obj is None:
            authcode = GeogTran.get_authcode_from_ct_wkt2(self.ct_wkt2)
            logger.warning(f"The ESRI WKT for transformation {authcode} is None!")
            return None

        if self.is_vertical_ct:
            # For vertical transformations, use VERTCS
            wkt_parts = [
                f"VERTTRAN[\"{self.vtran.vtran_name}\"",
                self.vtran.geogcs_wkt,
                self.vtran.src_vertcs_wkt,
                self.vtran.trg_vertcs_wkt,
                f"VTMETHOD[\"{self.vtran.vtmethod}\"]",
            ]
        else:
            wkt_parts = [
                f"GEOGTRAN[\"{self.geogtran.geogtran_name}\"",
                self.geogtran.src_geogcs_wkt,
                self.geogtran.trg_geogcs_wkt,
                f"METHOD[\"{self.geogtran.method}\"]",
            ]

        # Add transformation parameters
        transformation = self.vtran if self.is_vertical_ct else self.geogtran

        for param_name, param_value in transformation.parameters.items():
            if 'gridfile' in param_name.lower():
                # wkt_parts.append(f'PARAMETER[\"{param_value}\",0.0]')
                for grid_param_name, grid_param_value in param_value.items():
                    wkt_parts.append(f'PARAMETER[\"{grid_param_name}\",{grid_param_value}]')
            else:
                wkt_parts.append(f"PARAMETER[\"{param_name}\",{param_value}]")

        # Add operation accuracy if available
        if transformation.operationaccuracy is not None:
            wkt_parts.append(f"OPERATIONACCURACY[{transformation.operationaccuracy}]")

        # Add authority if available
        if transformation.authority:
            wkt_parts.append(f"AUTHORITY[\"{transformation.authority}\",{transformation.code}]")

        # Join all parts of the WKT string and close it with a bracket
        esri_wkt = ",".join(filter(None, wkt_parts)) + ']'

        # Replace the ESRI WKT generated by PROJ with the WKT from ESRI PE for the CRS in CRS_TO_MODIFY
        if self.src_crs_authcode in GeogTran.CRS_TO_MODIFY:
            esri_wkt = self.replace_proj_wkt_with_esri_wkt()
            esri_wkt = EsriWktDynamicGenerator.add_authority_to_CRS_wkt(esri_wkt, self.ct_wkt2)

        return esri_wkt






class EsriWktDynamicGenerator(object):
    CRS = 'crs'
    ROOT_PROJ_CRS   = 'PROJCRS'
    ROOT_GEOGCS_CRS = 'GEOGCS'
    PROJECTION      = 'METHOD'
    PARAMETER       = 'PARAMETER'
    AUTHORITY       = 'AUTHORITY'
    WKT1_ESRI       = 'WKT1_ESRI'
    DIRNAME        = os.path.abspath(os.path.dirname(__file__))
    UNITS_MAPPER_FILE_PATH            = os.path.join(DIRNAME, "ESRI/Mapping_units_name_ogc_to_esri.csv")
    ESRI_PE_GEOGTRAN_FILE_PATH        = os.path.join(DIRNAME, "ESRI/pe_list_geogtran.json")
    ESRI_PE_PROJCS_FILE_PATH          = os.path.join(DIRNAME, "ESRI/pe_list_projcs.json")
    ESRI_PE_GEOGCS_FILE_PATH          = os.path.join(DIRNAME, "ESRI/pe_list_geogcs.json")
    # OGC WKT2 cache paths (same as GeoRepository in EpsgManifestGenerator)
    LOCAL_CACHE                       = os.path.join(DIRNAME, '.http_cache')
    OGC_WKT_CACHE                     = os.path.join(LOCAL_CACHE, "OgcWktCache")
    CRS_OGC_WKT_CACHE                 = os.path.join(OGC_WKT_CACHE, "CrsWkt2.json")
    CTS_OGC_WKT_CACHE                 = os.path.join(OGC_WKT_CACHE, "TrfWkt2.json")
    LAMBERT_CONIC_CONFORMAL_1SP       = 'Lambert Conic Conformal (1SP)'
    TRANSVERSE_MERCATOR               = 'Transverse Mercator'
    MERCATOR_VARIANT_A                = 'Mercator (variant A)'
    LAMBERT_CONIC_CONFORMAL_2SP       = 'Lambert Conic Conformal (2SP)'
    HOTINE_OBLIQUE_MERCATOR_VARIANT_B = 'Hotine Oblique Mercator (variant B)'
    ALBERS_EQUAL_AREA                 = 'Albers Equal Area'
    LAMBERT_CYLINDRICAL_EQUAL_AREA    = 'Lambert Cylindrical Equal Area'
    ANGLE_FROM_RECTIFIED_TO_SKEW_GRID = 'Angle from Rectified to Skew Grid'
    POLAR_STEREOGRAPHIC_VARIANT_A     = 'Polar Stereographic (variant A)'
    POLAR_STEREOGRAPHIC_VARIANT_B     = 'Polar Stereographic (variant B)'
    MERCATOR_VARIANT_C                = 'Mercator (variant C)'
    LAMBERT_AZIMUTHAL_EQUAL_AREA      = 'Lambert Azimuthal Equal Area'
    AMERICAN_POLYCONIC                = 'American Polyconic'

    @staticmethod
    def get_ogc_wkt2_from_cache(auth_code: str, entity_type: str) -> str:
        """
        Retrieves OGC WKT2 from the local cache if available.

        Parameters:
        -----------
        auth_code: The authority code (e.g., 'EPSG:4326').
        entity_type: Either 'crs' or 'transformation'.

        Returns:
        --------
        The cached OGC WKT2 string, or None if not found.
        """
        cache_file = EsriWktDynamicGenerator.CRS_OGC_WKT_CACHE if entity_type == 'crs' else EsriWktDynamicGenerator.CTS_OGC_WKT_CACHE
        try:
            if os.path.exists(cache_file):
                with open(cache_file, 'r', encoding='utf-8') as f:
                    cache_dict = json.load(f)
                return cache_dict.get(auth_code)
        except Exception as err:
            logger.debug(f'Failed to read OGC WKT2 cache for {auth_code}: {err}')
        return None


    @staticmethod
    def get_crs_wkt2_from_url(headers: dict, url: str, code_value: str, authority: str = 'EPSG') -> str:
        """
        Requests the WKT2 for a Coordinate Reference System (CRS) from a URL.
        Checks the local cache first before making an HTTP request.

        Parameters:
        -----------
        headers: Headers to include in the request.
        url: The base URL for the request.
        code_value: The code value of the CRS.
        authority: The authority for the code (default: 'EPSG').

        Returns:
        --------
        The WKT string for the CRS, or None if the request fails.
        """
        # Check local cache first
        auth_code = f"{authority}:{code_value}"
        cached_wkt = EsriWktDynamicGenerator.get_ogc_wkt2_from_cache(auth_code, 'crs')
        if cached_wkt:
            return cached_wkt

        # Fallback to HTTP request
        crs_url = url + f"CoordRefSystem/{code_value}/export/?format=wkt&formatVersion=2"
        headers = headers if headers else {'Accept': 'application/json'}
        try:
            response = requests.get(crs_url, headers=headers, timeout=60)
            return response.text if response.ok else None
        except requests.exceptions.RequestException as err:
            logger.error(f'Error on CRS request {crs_url}: {err}.')
        return None

    @staticmethod
    def get_ct_wkt2_from_url(headers: dict, url: str, code_value: str, authority: str = 'EPSG') -> str:
        """
        Requests the WKT for a Coordinate Transformation (CT) from a URL.
        Checks the local cache first before making an HTTP request.

        Parameters:
        -----------
        headers: Headers to include in the request.
        url: The base URL for the request.
        code_value: The code value of the CT.
        authority: The authority for the code (default: 'EPSG').

        Returns:
        --------
        A WKT string for the CT in format versions 2
        """
        # Check local cache first
        auth_code = f"{authority}:{code_value}"
        cached_wkt = EsriWktDynamicGenerator.get_ogc_wkt2_from_cache(auth_code, 'transformation')
        if cached_wkt:
            return cached_wkt

        # Fallback to HTTP request
        ct_url = url + f"Transformation/{code_value}/export/?format=wkt&formatVersion=2"
        headers = headers if headers else {'Accept': 'application/json'}
        wkt2 = None
        try:
            response = requests.get(ct_url, headers=headers, timeout=60)
            wkt2 = response.text if response.ok else None
            return wkt2
        except requests.exceptions.RequestException as err:
            logger.error('Error on CT request %s: %s.', ct_url, err)
        return None

    @staticmethod
    def generate_esri_wkt_formatted_output_crs(ogc_wkt2_output: str, auth_code: str) -> str:
        """
        Converts an OGC WKT2 formatted CRS string to an ESRI WKT formatted CRS string.

        This method checks the accepted projection methods and performs the necessary conversions
        from OGC to ESRI format for the given CRS code. It handles specific cases where the projection
        methods and parameters differ between OGC and ESRI formats.

        Parmaeter:
        ----------
        ogc_wkt2_output: The OGC WKT2 formatted CRS string.
        auth_code: The authorization code associated with the CRS.

        Returns:
        --------
        The ESRI WKT formatted CRS string.

        Specific Conversions:
        ---------------------
        Hotine Oblique Mercator (Variant B) to Rectified Skew Orthomorphic Center if parameters differ.
        Lambert Conformal Conic (1SP) to Lambert Conformal Conic 1SP and removes redundant parameters.
        Lambert Cylindrical Equal Area to Cylindrical Equal Area.
        Mercator Variant C to Mercator and adjusts parameter names.
        Polar Stereographic (variant A) to Stereographic North Pole and adjusts parameter names.
        Ensures Transverse Mercator method name is correctly set.
        """
        # getting the root name for the ogc wkt output
        root_name = ogc_wkt2_output.split(',')[0].split('[')[0]
        if root_name == EsriWktDynamicGenerator.ROOT_PROJ_CRS:
            # Fetching the method name for the Projection CRS
            method_name = ogc_wkt2_output.split(EsriWktDynamicGenerator.PROJECTION)[1].split(',')[0]. \
                replace('[', '').replace('"', '')

            esri_wkt_output, crs_obj = EsriWktDynamicGenerator.initialize_crs_and_convert_to_esri(ogc_wkt2_output)
            # EPSG method 'Hotine Oblique Mercator (Variant B)' has 7 parameters. However, the ESRI method
            # "Hotine_Oblique_Mercator_Azimuth_Center" which is mapped by pyproj only has 6. These methods are
            # equivalent if the parameter "angle from rectified to skew grid" ("XY_Plane_Rotation" in ESRI) is
            # equal to the "azimuth of initial line" ("Azimuth" in ESRI). If not, then ESRI method
            # 'Rectified_Skew_Orthomorphic_Center' should be used, which has these 7 parameters. The following
            # block of code changes the method name and inserts the missing (7th) parameter.
            # The name "Azimuth of initial line" was replaced with "Azimuth at projection centre" in EPSG August 2024.
            # Change of projection method should only happen if "Azimuth of initial line" and
            # "Angle from Rectified to Skew Grid" have different values, like for these CRS for instance:
            #   Timbalai 1948 / RSO Borneo (ch) (EPSG:29871)
            #   Timbalai 1948 / RSO Borneo (m) (EPSG:29873)
            # But for like HD72 / EOV (EPSG:23700) the projection method shall not happend
            if method_name == EsriWktDynamicGenerator.HOTINE_OBLIQUE_MERCATOR_VARIANT_B:
                proj_params = EsriWktDynamicGenerator.extract_crs_parameters(ogc_wkt2_output,
                                                                             "Azimuth at projection centre",
                                                                             "Angle from Rectified to Skew Grid")
                if proj_params["Azimuth at projection centre"] != proj_params['Angle from Rectified to Skew Grid']:
                    esri_wkt_output = re.sub('Hotine_Oblique_Mercator_Azimuth_Center',
                                                'Rectified_Skew_Orthomorphic_Center',
                                                esri_wkt_output, flags=re.IGNORECASE)
                    check_xy_rotation_param = 0
                    ogc_parameters = ogc_wkt2_output.split(EsriWktDynamicGenerator.PARAMETER)
                    for parameter in ogc_parameters:
                        if EsriWktDynamicGenerator.ANGLE_FROM_RECTIFIED_TO_SKEW_GRID in parameter:
                            check_xy_rotation_param += 1
                            xy_plain_rotation_parameter = parameter.split(',')[1]
                            esri_wkt_output = esri_wkt_output.split(EsriWktDynamicGenerator.PARAMETER)
                            esri_wkt_output.insert(-3, f'["XY_Plane_Rotation",{xy_plain_rotation_parameter}], ')
                            esri_wkt_output = EsriWktDynamicGenerator.PARAMETER.join(esri_wkt_output)
                    if check_xy_rotation_param == 1:
                        logger.debug('Successfull change method '
                                    'Hotine_Oblique_Mercator_Azimuth_Center to '
                                    'Rectified_Skew_Orthomorphic_Center')
                    else:
                        logger.error('Something went wrong changing method '
                                    'Hotine_Oblique_Mercator_Azimuth_Center to '
                                    'Rectified_Skew_Orthomorphic_Center for CODE ' + auth_code.code)

            # EPSG method 'Lambert_Conformal_Conic (1SP)' has 5 parameters.
            # It gets translated by pyproj to 'Lambert_Conformal_Conic' which has 6 (or 7 overloaded) parameters in
            # ESRI, with a repeated parameter 'Standard_Parallel_1'.
            # This works in the Esri projection engine (pe.dll) but not in Apache SIS used in OSDU.
            # Therefore, in SIS and ESRI we should use the method 'Lambert_Conformal_Conic_1SP' which has the
            # 5 EPSG parameters.The following code changes the projection method name and removes the superfluous
            # parameter 'Standard_Parallel_1'

            if method_name == EsriWktDynamicGenerator.LAMBERT_CONIC_CONFORMAL_1SP:
                esri_wkt_output = re.sub('Lambert_Conformal_Conic', 'Lambert_Conformal_Conic_1SP',
                                            esri_wkt_output, flags=re.IGNORECASE)
                esri_wkt_output_split_by_parameter = esri_wkt_output.split(EsriWktDynamicGenerator.PARAMETER)
                esri_wkt_output_array = []
                for split_value in esri_wkt_output_split_by_parameter:
                    if not 'Standard_Parallel_1' in split_value:
                        esri_wkt_output_array.append(split_value)
                # Put the string back together with the field removed
                esri_wkt_output_parameter_removed = EsriWktDynamicGenerator.PARAMETER.join(esri_wkt_output_array)
                # But... if the parameter was the last in the list then too much got removed and we need to
                # put that back.This relies on '],' after the PARAMETER (without a space before the comma).
                if 'Standard_Parallel_1' in split_value:
                    esri_wkt_output_parameter_removed += '],'.join(split_value.split('],')[1:])
                esri_wkt_output = esri_wkt_output_parameter_removed


            # EPSG method 'Lambert Cylindrical Equal Area' is called 'Cylindrical_Equal_Area' in ESRI:
            if method_name == EsriWktDynamicGenerator.LAMBERT_CYLINDRICAL_EQUAL_AREA:
                esri_wkt_output = re.sub('Lambert Cylindrical Equal Area','Cylindrical_Equal_Area',
                                            esri_wkt_output, flags=re.IGNORECASE)

            # EPSG method 'Mercator Variant C' is called 'Mercator_Variant_C' in ESRI PE (pyproj calls it "Mercator_(variant_C)")
            # However, ESRI seems to use only "Mercator" in their own definitions, regardless of variant.
            # Petrel fails if the PE naming "Mercator_Variant_C" is used.
            # In addition, pyproj fails to convert the parameters to ESRI naming.
            # Ex "Latitude of 1st standard parallel" shall be "Standard_Parallel_1"
            if method_name == EsriWktDynamicGenerator.MERCATOR_VARIANT_C:
                replacements = {r"Mercator_\(variant_C\)": "Mercator",
                                "Latitude of 1st standard parallel": "Standard_Parallel_1",
                                "Latitude of false origin": "Latitude_Of_Origin",
                                "Longitude of false origin": "Central_Meridian",
                                "Easting at false origin": "False_Easting",
                                "Northing at false origin": "False_Northing"}

                # Create the regular expression pattern
                for ogc_name, esri_name in replacements.items():
                    esri_wkt_output = re.sub(ogc_name,esri_name,esri_wkt_output, flags=re.IGNORECASE)


            # EPSG method 'Polar Stereographic (variant A)' is called 'Stereographic_North_Pole' in ESRI PE (pyproj calls it "Polar_Stereographic")
            if method_name == EsriWktDynamicGenerator.POLAR_STEREOGRAPHIC_VARIANT_A:
                replacements = {"latitude_of_origin": "Standard_Parallel_1",
                                "central_meridian": "Central_Meridian",
                                "false_easting": "False_Easting",
                                "false_northing": "False_Northing"}

                esri_wkt_output = EsriWktDynamicGenerator.remove_parameter_from_esri_wkt(esri_wkt_output, 'scale_factor')
                esri_wkt_output = re.sub(r'PROJECTION\["([^"]+)"','PROJECTION["Stereographic_North_Pole"', esri_wkt_output)

                # Create the regular expression pattern
                for ogc_name, esri_name in replacements.items():
                    esri_wkt_output = re.sub(ogc_name,esri_name,esri_wkt_output, flags=re.IGNORECASE)

            # Just to ensure correct method if pyproj use something different
            if method_name == EsriWktDynamicGenerator.TRANSVERSE_MERCATOR:
                esri_wkt_output = re.sub(r'PROJECTION\["([^"]+)"','PROJECTION["Transverse_Mercator"',esri_wkt_output)



            # Append the WKT AUTHORITY to ESRI WKT by extracting it from the OGC string:
            if 'AUTHORITY' not in esri_wkt_output:
                esri_wkt_output = EsriWktDynamicGenerator.add_authority_to_CRS_wkt(esri_wkt_output, ogc_wkt2_output)


            # Swap the order of the standard parallels if they exist in the ESRI WKT. EPSG and ESRI have different
            # order of these projection parameters in the WKT.
            esri_wkt_output = EsriWktDynamicGenerator.swap_order_standard_parallels_based_on_mag(esri_wkt_output, auth_code)


            return esri_wkt_output


        elif ((root_name == 'GEOGCRS') or
             (root_name == 'COMPOUNDCRS') or
             (root_name == 'VERTCRS') or
             (root_name == 'ENGCRS')):

            esri_wkt_output, crs_obj = EsriWktDynamicGenerator.initialize_crs_and_convert_to_esri(ogc_wkt2_output)
            return esri_wkt_output

        else:
            logger.warning(f'No WKT generated for {auth_code.auth}:{auth_code.code}')
            return

    @staticmethod
    def swap_order_standard_parallels_based_on_mag(wkt, crs_auth_code):
        """
        Swap the value of Standard_Parallel_1 and Standard_Parallel_2
        to match the order used by ESRI. If the parameters are not found,
        the WKT is returned unchanged.

        """
        sp1_pattern = r'PARAMETER\["Standard_Parallel_1",([0-9.+-]+)\]'
        sp2_pattern = r'PARAMETER\["Standard_Parallel_2",([0-9.+-]+)\]'

        # Search for the Standard_Parallel_1 and Standard_Parallel_2 values
        sp1_match = re.search(sp1_pattern, wkt)
        sp2_match = re.search(sp2_pattern, wkt)

        # Check if both parameters are present in the WKT
        if sp1_match and sp2_match:
            sp1_value = sp1_match.group(1)
            sp2_value = sp2_match.group(1)

            # Only swap if Standard_Parallel_1 is greater than Standard_Parallel_2
            if sp1_value > sp2_value:
                wkt = re.sub(sp1_pattern, f'PARAMETER["Standard_Parallel_1",{sp2_value}]', wkt)
                wkt = re.sub(sp2_pattern, f'PARAMETER["Standard_Parallel_2",{sp1_value}]', wkt)

                # Log the information about the swap
                str_auth_code = str(crs_auth_code)
                logger.info(f"Swapped Standard_Parallel_1 and Standard_Parallel_2 in {str_auth_code}. "
                            f"New values: Standard_Parallel_1={sp2_value}, Standard_Parallel_2={sp1_value}")
            return wkt
        else:
            # If one or both parameters are not found, return the original WKT
            return wkt


    @staticmethod
    def initialize_crs_and_convert_to_esri(ogc_wkt2_output) -> Tuple[str, pyproj.CRS]:
        """
        Method that initialize a CRS object in Pyproj by Well Known Text (WKT)
        and exports the CRS definition in ESRI WKT. If it fails by using the already
        existing WKT_GDAL (WKT1), it will use WKT_2019 (WKT2) instead.
        """

        crs_obj = CRS.from_wkt(ogc_wkt2_output)
        esri_wkt_output = crs_obj.to_wkt(version=EsriWktDynamicGenerator.WKT1_ESRI)

        esri_wkt_output = EsriWktDynamicGenerator.add_authority_to_CRS_wkt(esri_wkt_output, ogc_wkt2_output)
        esri_wkt_output = EsriWktDynamicGenerator.replace_ogc_naming_on_units_in_crs(esri_wkt_output)
        # PROJ adds GCS_ as prefix on every geographic CRS consistenty, even if the ESRI PE dont have this prefix. To comply with
        # the ESRI PE, a renaming is therefore necessary. If a custom definition add original name of CT extracted from the OGC WKT
        if 'EPSG' in EsriWktDynamicGenerator.get_authority_from_ogc_wkt2(ogc_wkt2_output).upper():
            esri_wkt_output = EsriWktDynamicGenerator.replace_geogcs_name_with_PE_name(esri_wkt_output, ogc_wkt2_output)
        else:
            # Add "original" name (not modified by pyproj) if custom CRS
            esri_wkt_output = EsriWktDynamicGenerator.substitute_names_extracted_from_ogc_wkt(crs_obj, ogc_wkt2_output, esri_wkt_output)

        return esri_wkt_output, crs_obj


    @staticmethod
    def extract_crs_parameters(wkt, *parameter_names):
        """
        Extract specified parameters from a WKT representation of a CRS.

        Parameters:
        wkt (str): The WKT string of the CRS.
        parameter_names: The names of the parameters to be extracted.

        Returns:
        dict: A dictionary where keys are parameter names and values are their respective values.
        """
        parameters = {}
        for name in parameter_names:
            # The pattern looks for the parameter name, then captures the following floating-point number
            pattern = re.compile(r'PARAMETER\["' + re.escape(name) + r'",([^,]+)')
            match = pattern.search(wkt)
            if match:
                parameters[name] = float(match.group(1))
        return parameters


    @staticmethod
    def replace_geogcs_name_with_PE_name(esri_wkt_output:str, ogc_wkt_output:str, trans_wkt:bool=False) -> str:
        """
        Pyproj/PROJ adds "GCS_" in front of all geographic CRS, even if they dont have this prefix in
        the ESRI projection engine. This method is replacing the PROJ name with the name given in ESRI PE.
        """
        try:
            with open(EsriWktDynamicGenerator.ESRI_PE_GEOGCS_FILE_PATH, encoding='utf-8') as fid:
                esri_pe_dict = json.load(fid)['GeographicCoordinateSystems']
            entity_auth, enity_code = EsriWktDynamicGenerator.extract_authority_and_code_from_esri_wkt(esri_wkt_output)
            crs_obj = CRS.from_wkt(ogc_wkt_output)
            crs_code = str(crs_obj.geodetic_crs.to_json_dict()["id"]["code"])
            esri_pe_dict_names = {str(esri_pe_dict[i]['wkid']): esri_pe_dict[i]['name'] for i in range(len(esri_pe_dict))}
            esri_name = esri_pe_dict_names[crs_code]
            name_match = re.search(r'GEOGCS\["([^"]+)"', esri_wkt_output)
            if name_match:
                proj_name = name_match.group(1)
                esri_wkt_output = esri_wkt_output.replace(proj_name, esri_name)
                if not trans_wkt and proj_name!=esri_name:
                    logger.info("The PROJ name of EPSG:%s is replaced with name from ESRI PE (%s -> %s) for crs %s:%s ",crs_code, proj_name, esri_name, entity_auth, enity_code)
                elif trans_wkt and proj_name!=esri_name:
                    logger.info("The PROJ name of EPSG:%s is replaced with name from ESRI PE (%s -> %s) for transformation %s:%s ",crs_code, proj_name, esri_name, entity_auth, enity_code)
                return esri_wkt_output
        except:
            return esri_wkt_output

    @staticmethod
    def replace_projcs_name(crs_obj: pyproj.CRS, ogc_wkt2: str, esri_wkt: str) -> str:
        """
        Extracts the PROJCRS name from the OGC WKT 2 string and replaces the
        corresponding name in the ESRI WKT string if the authority is not "EPSG".

        Parameters:
        -----------
        crs_obj: The CRS object to check the authority.
        ogc_wkt2: The OGC WKT 2 string to extract names from.
        esri_wkt: The ESRI WKT string to replace names in.
        """
        # Extract the authority from the CRS object
        authority = crs_obj.to_json_dict()["id"]["authority"].upper()
        # Extract the PROJCRS name from the OGC WKT 2 string
        projcrs_name_match = re.search(r'PROJCRS\["([^"]+)"', ogc_wkt2)
        if authority != "EPSG" and projcrs_name_match:
            projcrs_name = projcrs_name_match.group(1)
            esri_wkt = re.sub(r'PROJCS\["[^"]+"', f'PROJCS["{projcrs_name}"', esri_wkt)

        return esri_wkt

    @staticmethod
    def replace_geogcs_name(ogc_wkt2: str, esri_wkt: str) -> str:
        """
        Extracts the GEOGCRS from the OGC WKT 2 string and replaces the
        corresponding names in the ESRI WKT string.

        Parameters:
        -----------
        ogc_wkt2: The OGC WKT 2 string to extract names from.
        esri_wkt: The ESRI WKT string to replace names in.
        """
        # Extract the GEOGCRS from the OGC WKT 2 string
        geogcrs_name_match = re.search(r'GEOGCRS\["([^"]+)"', ogc_wkt2)

        if geogcrs_name_match:
            geogcrs_name = geogcrs_name_match.group(1)
            esri_wkt = re.sub(r'GEOGCS\["GCS_[^"]+"', f'GEOGCS["{geogcrs_name}"', esri_wkt)

        return esri_wkt
    
    @staticmethod
    def replace_datum_name(ogc_wkt2: str, esri_wkt: str) -> str:
        """
        Extracts the DATUM from the OGC WKT 2 string and replaces the
        corresponding names in the ESRI WKT string.

        Parameters:
        -----------
        ogc_wkt2: The OGC WKT 2 string to extract names from.
        esri_wkt: The ESRI WKT string to replace names in.
        """
        # Extract the DATUM from the OGC WKT 2 string
        datum_name_match = re.search(r'DATUM\["([^"]+)"', ogc_wkt2)

        if datum_name_match:
            datum_name = datum_name_match.group(1)
            esri_wkt = re.sub(r'DATUM\["D_[^"]+"', f'DATUM["{datum_name}"', esri_wkt)

        return esri_wkt

    @staticmethod
    def preserve_name_of_custom_geogcs_and_datums(crs_obj: pyproj.CRS, crs_wkt2:str, esri_wkt: str) -> str:
        """
        Strips the "GCS_" and "D_" prefixes from the ESRI WKT of custom geographic CRSs and datums.

        Ex: "GCS_ST_ITRF2008_2013_8_G1200002" → "ST_ITRF2008_2013_8_G1200002"
            "D_ST_ITRF2008_2013_8_D1300002"   → "ST_ITRF2008_2013_8_D1300002"
        """
        if crs_obj.is_projected:
            if crs_obj.geodetic_crs.to_json_dict()["id"]["authority"].upper() != "EPSG":
                esri_wkt = EsriWktDynamicGenerator.replace_geogcs_name(crs_wkt2, esri_wkt)
        else:
            if crs_obj.to_json_dict()["id"]["authority"].upper() != "EPSG":
                esri_wkt = EsriWktDynamicGenerator.replace_geogcs_name(crs_wkt2, esri_wkt)

        if crs_obj.datum.to_json_dict()["id"]["authority"].upper() != "EPSG":
            esri_wkt = EsriWktDynamicGenerator.replace_datum_name(crs_wkt2, esri_wkt)
        return esri_wkt

    @staticmethod
    def substitute_names_extracted_from_ogc_wkt(crs_obj: pyproj.CRS, ogc_wkt2_output:str, esri_wkt_output:str):
        """
        Method that extracts name for CRS and datum from WKT and replaces the
        Pyproj naming with the naming from OGC. This method is only used for WKT
        that contains custom definitions to preserve the original naming.

        Ex:
        Original name: 'ST_ITRF2008(2013.8)_D1300002'
        pyproj name: D_ST_ITRF2008_2013_8_D1300002 (adding "D_" and removes parentheses)
        """
        esri_wkt_output = EsriWktDynamicGenerator.replace_projcs_name(crs_obj, ogc_wkt2_output, esri_wkt_output)
        esri_wkt_output = EsriWktDynamicGenerator.preserve_name_of_custom_geogcs_and_datums(crs_obj, ogc_wkt2_output, esri_wkt_output)

        return esri_wkt_output

    @staticmethod
    def add_authority_to_CRS_wkt(esri_wkt_output, ogc_wkt2_output):
        """
        Method that extracts authority from CRS object and adds it in end of
        the CRS ESRI WKT string.
        """
        auth = EsriWktDynamicGenerator.get_authority_from_ogc_wkt2(ogc_wkt2_output)
        if EsriWktDynamicGenerator.AUTHORITY in auth:
            esri_wkt_output = ','.join([esri_wkt_output[:-1], auth])
        return esri_wkt_output


    @staticmethod
    def get_authority_from_ogc_wkt2(ogc_wkt_output):
        """
        Method that extracts authority from the end of a OGC WKT string.
        """
        authority = ','.join(ogc_wkt_output.split(',')[-2:]).split(',')
        authority = authority[0] +',' + authority[1].replace('"', '')
        return authority.replace("ID", "AUTHORITY")


    @staticmethod
    def remove_parameter_from_esri_wkt(wkt_string, param_to_remove):
        """
        A function that removes a specified parameter from an ESRI WKT string.
        Ex: "scale_factor"
        """
        pattern = rf"PARAMETER\[\"{param_to_remove}\",\s*([\d.-]+)\s*\],"
        wkt_string = re.sub(pattern, "", wkt_string, flags=re.IGNORECASE)
        return wkt_string

    @staticmethod
    def extract_value_of_param_from_wkt(wkt_string, param):
        """
        Method that extracts the value of the
        specified paramater from WKT. Ex: "Latitude_Of_Origin"
        """
        match = re.search(rf'PARAMETER\["{param}",([^]]+)', wkt_string)
        param_value = None
        if match:
            param_value = match.group(1)
        return param_value

    @staticmethod
    def replace_ogc_naming_on_units_in_crs(esri_wkt_output):
        """
        Some of the units don't get converted to ESRI dialect by Pyproj.
        This function substitutes the OGC naming with ESRI based on a mapping
        CSV file that is created based on the EPSG database and ESRI Projection Engine.
        """
        df_mapper = pd.read_csv(EsriWktDynamicGenerator.UNITS_MAPPER_FILE_PATH)
        for _, name in df_mapper.iterrows():
            pattern = r'\b' + re.escape(name.iloc[1]) + r'\b'
            esri_wkt_output = re.sub(pattern, name.iloc[2], esri_wkt_output, flags=re.IGNORECASE)
        return esri_wkt_output

    @staticmethod
    def extract_datum_from_ogc_wkt2(ogc_wkt2_output):
        """Extract datum from OGC WKT"""
        datum = ogc_wkt2_output.split('DATUM')[1].split(',')[0].replace('[', '').replace('"', '').replace(']','')
        return datum

    @staticmethod
    def replace_ellipsoid_name_of_POSGAR_datums(esri_wkt_output):
        """Replaces ellipsoid of POSGAR in a the ESRI WKT for both CRS and CT"""
        to_replace = 'SPHEROID["WGS_1984",6378137.0,298.257223563]'
        replace_by = 'SPHEROID["GRS_1980",6378137.0,298.257222101]'
        esri_wkt_output = esri_wkt_output.replace(to_replace,replace_by)
        return esri_wkt_output

    @staticmethod
    def extract_authority_and_code_from_esri_wkt(esri_wkt_output):
        """Extract the authority and code from the end of a ESRI WKT"""
        auth = esri_wkt_output.split('AUTHORITY')[1].split(',')[0].replace('[', '').replace('"', '').replace(']','')
        code = esri_wkt_output.split('AUTHORITY')[1].split(',')[1].replace('[', '').replace('"', '').replace(']','')
        return auth, code

    @staticmethod
    def find_indices_of_attribute(trans_ogc_wkt_str, attribute_name):
        """
        Function that loops through the input string and finds the
        start index and end index of a defined attribute in the WKT-string. Ex: "GEOGCS"
        The function keeps track of the nested brackets to ensure that it finds
        the correct "]]" that closes the defined attribute. This function finds
        all indices for every occurency of attribute_name

        Parameters
        ----------
        trans_ogc_wkt_str : The transformation WKT-string in the OGC dialect
        attribute_name : The attribute to find the indexes for (ex:"GEOGCS")

        Returns
        -------
        indices = A list of tuples containing start and stop index for every occurency of attribute name
        """
        indices = []
        start_index = trans_ogc_wkt_str.find(f"{attribute_name}[")
        while start_index != -1:
            stack = [] # list for keeping track of the nested brackets
            for i, char in enumerate(trans_ogc_wkt_str[start_index:]):
                if char == "[":
                    stack.append(char)
                elif char == "]":
                    stack.pop()
                    if not stack:
                        end_index = start_index + i + 1
                        indices.append((start_index, end_index))
                        break
            start_index = trans_ogc_wkt_str.find(f"{attribute_name}[", end_index)
        return indices

    @staticmethod
    def get_esri_for_crs(header: str, url: str, crs_auth_code: PR.AuthorityCode):
        try:
            ogc_wkt2_crs_output = EsriWktDynamicGenerator.get_crs_wkt2_from_url(header, url, crs_auth_code.code, crs_auth_code.auth)
            if ogc_wkt2_crs_output is not None:
                return EsriWktDynamicGenerator.generate_esri_wkt_formatted_output_crs(ogc_wkt2_crs_output, crs_auth_code)
            else:
                logger.warning("No Coordinate Reference System can be found for code: %s", crs_auth_code.code)
                return None
        except Exception as e:
            logger.warning(f"Failed to generate ESRI WKT for CRS {crs_auth_code.code}: {e}")
            return None

    @staticmethod
    def get_esri_for_ct(header: str, url: str, ct_auth_code: PR.AuthorityCode):
        try:
            ogc_wkt2_ct_output = EsriWktDynamicGenerator.get_ct_wkt2_from_url(header, url, ct_auth_code.code, ct_auth_code.auth)
            if ogc_wkt2_ct_output is not None:
                return GeogTran(ogc_wkt2_ct_output).generate_esri_wkt_for_ct()
            else:
                logger.warning("No Coordinate Transformation can be found for code: %s", ct_auth_code.code)
                return None
        except pyproj.exceptions.ProjError as e:
            ogc_wkt1_ct_output = EsriWktCTgenerator.get_ct_wkt1_from_url(header, url, ct_auth_code.code)
            if ogc_wkt1_ct_output is not None:
                return EsriWktCTgenerator().generate_esri_wkt_based_on_ogc_wkt1(ogc_wkt1_ct_output, ogc_wkt2_ct_output)
            else:
                logger.warning("No Coordinate Transformation can be found for code: %s", ct_auth_code.code)
                return None
        except Exception as e:
            logger.warning(f"Failed to generate ESRI WKT for transformation {ct_auth_code.code}: {e}")
            return None
        







class EsriWktCTgenerator(EsriWktDynamicGenerator):
    """
    Class for generating ESRI WKT for Coordinate Transformations (CT) based on OGC WKT 1.
    Used in cases where pyproj fails to create a transformer object, such as for custom 
    grid transformations with a "dummy" grid file, for instance.
    """
    PROJ_DIR = os.path.abspath(os.path.dirname(__file__))
    GRID_CT_PARAM_MAPPER_FILE_PATH  = os.path.join(PROJ_DIR, "ESRI/Mapping_grid_trans_parameter_ogc_to_esri.json")

    # Mapping transformation methods name from OGC to ESRI
    OGC_TO_ESRI_MAPPING = {
        'Geocentric_translations_geog2D_domain': 'Geocentric_Translation',
        'Position_Vector_transformation_geog2D_domain': 'Position_Vector',
        'Coordinate_Frame_rotation_geog2D_domain': 'Coordinate_Frame',
        'Molodensky-Badekas_CF_geog2D_domain': 'Molodensky_Badekas',
        'Geographic2D_offsets': 'Geographic_2D_Offset',
        'Longitude_rotation': 'Longitude_Rotation',
        '-Axis': '_Axis',
        'translation': 'Translation',
        'rotation': 'Rotation',
        'difference': 'Difference',
        'Ordinate_1_of_evaluation_point': 'X_Coordinate_of_Rotation_Origin',
        'Ordinate_2_of_evaluation_point': 'Y_Coordinate_of_Rotation_Origin',
        'Ordinate_3_of_evaluation_point': 'Z_Coordinate_of_Rotation_Origin',
    }

    def __init__(self):
        super().__init__()

    def extract_geogtran_method(self, ogc_wkt_output):
        """Extract CT method from OGC WKT"""
        return ogc_wkt_output.split('METHOD')[1].split(',')[0].replace('[', '').replace('"', '').replace(']','')

    def extract_crscode_from_transWKT(self, trans_WKT_ogc):
        """
        Function that extracts EPSG code from the two CRSs that are
        included in the transformation string. Returns a tuple. (ex:('4202', '4326'))
        """
        if not "ENGCRS" in trans_WKT_ogc:
            indices = self.find_indices_of_attribute(trans_WKT_ogc, 'GEOGCS')
            epsg_codes = []
            for i in range(len(indices)):
                geo_str = trans_WKT_ogc[indices[i][0]:indices[i][1]]
                idx = geo_str.rindex('AUTHORITY[')
                epsg_codes.append(re.findall('[0-9]+', geo_str[idx:-1])[0])
            return tuple(epsg_codes)
        else:
            return EsriWktDynamicGenerator.extract_crscode_from_engineering_transWKT(trans_WKT_ogc)
        
    @staticmethod
    def get_ct_wkt1_from_url(headers: dict, url: str, code_value: str) -> str:
        """
        Requests the WKT for a Coordinate Transformation (CT) from a URL.

        Parameters:
        -----------
        headers: Headers to include in the request.
        url: The base URL for the request.
        code_value: The code value of the CT.

        Returns:
        --------
        A tuple containing the WKT strings for the CT in both format versions 1, or None if the request fails.
        """

        ct_url = url + f"Transformation/{code_value}/export/?format=wkt&formatVersion=1"
        headers = headers if headers else {'Accept': 'application/json'}
        wkt2 = None
        try:
            response = requests.get(ct_url, headers=headers, timeout=60)
            wkt2 = response.text if response.ok else None
            return wkt2
        except requests.exceptions.RequestException as err:
            logger.error('Error on CT request %s: %s.', ct_url, err)
        return None
        
    def strip_WKT_GDAL_to_ESRI_wkt(self, wkt_string, attributes_to_remove):
        """
        A function that runs through a WKT-wkt_string and removes the parts
        defined in the list "attributes_to_remove". To convert fra WKT_GDAL to
        WKT1_ESRI word_to_remove could be ["AXIS","AUTHORITY"]

        Parameters
        ----------
        wkt_string : A full WKT string for transformation on the WKT_GDAL dialect (WKT Version 1 in EGR)
        attributes_to_remove : List if words to remove from input WKT string. Ex: ["AXIS","AUTHORITY"]

        Returns
        -------
        wkt_string : A stripped down WKT string that contains only the attribute that the ESRI dialect shall contain
        """
        AUTHORITY_COUNT = 0
        n_authority = wkt_string.count('AUTHORITY')
        for word in attributes_to_remove:
            while word in wkt_string:
                pattern = re.compile(rf"{word}.*?\]")
                match = re.search(pattern, wkt_string)
                # If a match is found, get the start and end index of the match
                if match:
                    start_index = match.start() - 1
                    end_index = match.end()
                    if word == 'AUTHORITY':
                        AUTHORITY_COUNT +=1
                    if AUTHORITY_COUNT == n_authority: # prevents removing the last AUTHORITY since it contains EPSG code for crs_from
                        break
                    wkt_string = wkt_string[:start_index] + wkt_string[end_index:]
        return wkt_string
    

    def replace_ogc_naming_on_units_in_ct(self, esri_wkt_str:str) -> str:
        """Takes in a transformation WKT string and replace OGC units name by ESRI"""
        indices = sorted([tuple(chain.from_iterable(self.find_indices_of_attribute(esri_wkt_str, s))) for s in ['GEOGCS','ENGCRS','PROJCS']], reverse=False)
        for index in indices:
            try:
                wkt_part = self.replace_ogc_naming_on_units_in_crs(esri_wkt_str[index[0]:index[1]])
                esri_wkt_str = esri_wkt_str[:index[0]] + wkt_part + esri_wkt_str[index[1]:]
            except:
                pass
        return esri_wkt_str
    
    @staticmethod
    def add_operation_accuracy(esri_wkt_str, accuracy):
        return re.sub(r'(AUTHORITY\[.*?\])', r'{},\1'.format(accuracy), esri_wkt_str)

    def replace_ct_ogc_name_with_PE_name(self, esri_wkt_output, ct_code):
        """
        Replace CT name with name form ESRI Projection engine file
        "pe_geogtran.json"
        """
        try:
            with open(EsriWktDynamicGenerator.ESRI_PE_GEOGTRAN_FILE_PATH) as fid:
                esri_pe_dict = json.load(fid)['GeographicTransformations']
            esri_pe_dict_names = {str(esri_pe_dict[i]['wkid']): esri_pe_dict[i]['name'] for i in range(len(esri_pe_dict))}
            esri_name = esri_pe_dict_names[ct_code]
            name_match = re.search(r'GEOGTRAN\["([^"]+)"', esri_wkt_output)
            if name_match:
                ogc_name = name_match.group(1)
                esri_wkt_output = esri_wkt_output.replace(ogc_name, esri_name)
                return esri_wkt_output
        except:
            warning_msg = (f'No ESRI alias was found for transformation {ct_code} in the "pe_geogtran.json" '
                           f'from ESRI. EPSG name will be used for this transformation.')
            logger.warning(warning_msg)
            return esri_wkt_output

    def OGC_WKT_to_ESRI_WKT_trans(self, trans_WKT_ogc, words_to_remove, code_value, accuracy):
        """
        Method that through others methods is converting a OGC WKT string to ESRI WKT (transformation WKT)

        Parameters
        ----------
        trans_WKT_ogc   : A full WKT string for transformation on the WKT_GDAL dialect (WKT Version 1 in EGR)
        words_to_remove : List if words to remove from input WKT string (["AXIS","AUTHORITY"])

        Returns
        -------
        ESRI_WKT_trans : A stripped down WKT string that contains only the attribute that the ESRI dialect shall contain
        """
        # Extract EPSG codes for the CRS_from and CRS_to
        epsg_code_first, epsg_code_second = self.extract_crscode_from_transWKT(trans_WKT_ogc)
        # Remove attributes that don't exists in ESRI_WKT
        modified_ogc_wkt = self.strip_WKT_GDAL_to_ESRI_wkt(trans_WKT_ogc, words_to_remove)
        # Create ESRI_WKT by substituting OGC names with ESRI aliases
        ESRI_WKT_trans = modified_ogc_wkt
        indices = self.find_indices_of_attribute(modified_ogc_wkt, 'GEOGCS')
        try: ## add try/except for CRS that does not exist in PROJ
            first_GEOGCS_wkt  = CRS.from_epsg(epsg_code_first).to_wkt(version='WKT1_ESRI')  # create CRS object and extract WKT
            ESRI_WKT_trans = ESRI_WKT_trans.replace(modified_ogc_wkt[indices[0][0]:indices[0][1]], first_GEOGCS_wkt)
        except:
            pass
        try:
            second_GEOGCS_wkt = CRS.from_epsg(epsg_code_second).to_wkt(version='WKT1_ESRI') # create CRS object and extract WKT
            ESRI_WKT_trans = ESRI_WKT_trans.replace(modified_ogc_wkt[indices[1][0]:indices[1][1]],second_GEOGCS_wkt)
        except:
            pass

        # Replace OGC naming in crs_from and crs_to if exists
        ESRI_WKT_trans = self.replace_ogc_naming_on_units_in_ct(ESRI_WKT_trans)

        # Add "OPERATIONACCURACY" to ESRI_WKT
        operationAccuracy = f"OPERATIONACCURACY[{accuracy}]"
        ESRI_WKT_trans = self.add_operation_accuracy(ESRI_WKT_trans, operationAccuracy)

        ## -- Extract ESRI alias for the transformation and substitute OGC name with ESRI name
        auth_tran = self.get_last_authority(ESRI_WKT_trans, 'GEOGTRAN')
        if 'EPSG' in auth_tran.upper():
            ESRI_WKT_trans = self.replace_ct_ogc_name_with_PE_name(ESRI_WKT_trans, code_value)

        return ESRI_WKT_trans



    @staticmethod
    def remove_quotationMarks_from_numbers_in_wkt(trans_wkt):
        """
        Method for removing quotation marks from numbers in WKT if found.
        Ex: AUTHORITY["EPSG","4230"]  --> AUTHORITY["EPSG",4230]
        """
        pattern_replace = '"(-?\\d+(?:\\.\\d+)?)\\b"'
        return re.sub(pattern_replace, lambda match: match.group(1).replace('"', ''), trans_wkt)

    def map_grid_trans_parameter_ogc_to_esri(self, esri_wkt_output, ct_code):
        """
        Mapping the OGC naming of transformation parameters to ESRI naming.
        Ex transformation 15851:
        OGC naming: PARAMETERFILE[\"Latitude_Difference_file\",\"conus.las\"],PARAMETERFILE[\"Longitude_Difference_file\",\"conus.los\"]
        ESRI naming: PARAMETER[\"Dataset_conus\",0.0]
        """
        try:
            with open(EsriWktCTgenerator.GRID_CT_PARAM_MAPPER_FILE_PATH) as s_dict:
                substitution_dict = json.load(s_dict)
            wkt_temp = self.strip_WKT_GDAL_to_ESRI_wkt(esri_wkt_output, ["PARAMETERFILE"])
            indices = self.find_indices_of_attribute(wkt_temp,"METHOD")
            esri_wkt_output = wkt_temp.replace(esri_wkt_output[indices[0][0]+6:indices[0][1]], substitution_dict[str(ct_code)])
            return esri_wkt_output
        except:
            logger.warning(
                f"Transformation {ct_code} is not included in the "
                f"{EsriWktCTgenerator.GRID_CT_PARAM_MAPPER_FILE_PATH} file. Hence, the ESRI WKT for this "
                "transformation will not completely comply with the ESRI standard."
            )
            return esri_wkt_output
        
    @staticmethod
    def get_authority_from_ogc_wkt(ogc_wkt_output):
        """
        Method that extracts authority from the end of a OGC WKT string.
        """
        authority = ','.join(ogc_wkt_output.split(',')[-2:]).split(',')
        authority = authority[0] +',' + authority[1].replace('"', '')
        return authority

    @staticmethod
    def replace_geogcs_name_with_PE_name(esri_wkt_output:str, ogc_wkt_output:str, trans_wkt:bool=False) -> str:
        """
        Pyproj/PROJ adds "GCS_" in front of all geographic CRS, even if they dont have this prefix in
        the ESRI projection engine. This method is replacing the PROJ name with the name given in ESRI PE.
        """
        try:
            with open(EsriWktDynamicGenerator.ESRI_PE_GEOGCS_FILE_PATH) as fid:
                esri_pe_dict = json.load(fid)['GeographicCoordinateSystems']
            idx_start, idx_end = EsriWktDynamicGenerator.find_indices_of_attribute(ogc_wkt_output,attribute_name="GEOGCS")[0]
            entity_auth, enity_code = EsriWktDynamicGenerator.extract_authority_and_code_from_esri_wkt(esri_wkt_output)
            crs_code = str(CRS.from_wkt(ogc_wkt_output[idx_start:idx_end]).to_epsg())
            esri_pe_dict_names = {str(esri_pe_dict[i]['wkid']): esri_pe_dict[i]['name'] for i in range(len(esri_pe_dict))}
            esri_name = esri_pe_dict_names[crs_code]
            name_match = re.search(r'GEOGCS\["([^"]+)"', esri_wkt_output)
            if name_match:
                proj_name = name_match.group(1)
                esri_wkt_output = esri_wkt_output.replace(proj_name, esri_name)
                if not trans_wkt and proj_name!=esri_name:
                    logger.info("The PROJ name of EPSG:%s is replaced with name from ESRI PE (%s -> %s) for crs %s:%s ",crs_code, proj_name, esri_name, entity_auth, enity_code)
                elif trans_wkt and proj_name!=esri_name:
                    logger.info("The PROJ name of EPSG:%s is replaced with name from ESRI PE (%s -> %s) for transformation %s:%s ",crs_code, proj_name, esri_name, entity_auth, enity_code)
                return esri_wkt_output
        except:
            return esri_wkt_output
        

    def get_last_authority(self, wkt_string, attribute_name):
        """
        A function that runs through a WKT-wkt_string and extracts the last
        AUTHORITY instance of a GEOGCS, PROJCS or DATUM string.

        Parameters
        ----------
        wkt_string : A WKT string in the WKT_GDAL dialect

        Returns
        -------
        authority_str : The last AUTHORITY instance of a part of WKT (ex: AUTHORITY["EPSG","23031"] )
        """
        if attribute_name not in wkt_string:
            return ''
        indexes = self.find_indices_of_attribute(wkt_string, attribute_name)
        idx_start, idx_stop = indexes[0]
        wkt_string =  wkt_string[idx_start:idx_stop]
        n_authority = wkt_string.count('AUTHORITY')
        authority_str = ""
        pattern = re.compile(r"AUTHORITY.*?\]")
        matches = re.findall(pattern, wkt_string)
        authority_str = matches[n_authority-1]

        return authority_str
        

    def extract_names_from_ogc_wkt(self, ogc_wkt, ogc_wkt_from_repo= None):
        """
        Extracts names from a Well-Known Text (WKT) string representing a Coordinate Reference System (CRS)
        or a Coordinate Transformation (CT).

        Input:
        ------
        ogc_wkt (str): The Well-Known Text (WKT) string representing the CRS or CT.

        Returns:
        --------
        dict: A dictionary containing the extracted values.
            - If the WKT represents a CRS:
                - 'name_proj_crs' (str): The name of the projected CRS.
                - 'name_geogcs' (str): The name of the GEOGCS.
                - 'name_datum' (str): The name of the datum.
            - If the WKT represents a CT:
                - 'name_ct' (str): The name of the coordinate transformation.
                - 'name_geogcs' (str): The name of the GEOGCS.
                - 'name_datum' (str): The name of the datum.

        """
        # Extract last AUTHORITY for each substring (PROJCS,GEOGCS,DATUM etc..)
        auth_projcs = self.get_last_authority(ogc_wkt_from_repo, 'PROJCS')
        auth_geogcs = self.get_last_authority(ogc_wkt_from_repo, 'GEOGCS')
        auth_datum = self.get_last_authority(ogc_wkt_from_repo, 'DATUM')
        auth_tran = self.get_last_authority(ogc_wkt_from_repo, 'GEOGTRAN')

        result = {}
        # Extract name of PROJCS
        name_match = re.search(r'PROJCS\["([^"]+)"', ogc_wkt)
        if name_match and 'EPSG' not in auth_projcs:
            result['name_proj_crs'] = name_match.group(1)

        # Extract name of GEOGCS
        geogcs_match = re.search(r'GEOGCS\["([^"]+)"', ogc_wkt)
        if geogcs_match and 'EPSG' not in auth_geogcs:
            result['name_geogcs'] = geogcs_match.group(1)

        # Extract name of DATUM
        datum_match = re.search(r'DATUM\["([^"]+)"', ogc_wkt)
        if datum_match and 'EPSG' not in auth_datum:
            result['name_datum'] = datum_match.group(1)

        # Extract name of CT
        name_match = re.search(r'GEOGTRAN\["([^"]+)"', ogc_wkt)
        if name_match and 'EPSG' not in auth_tran:
            result['name_ct'] = name_match.group(1)
        return result
        
    @staticmethod
    def extract_ct_accuracy_from_wkt2(ogc_wkt_2019):
        """
        Method that takes in WKT2_2019 and extracts the operation accuracy attribute
        """
        start = ogc_wkt_2019.find("OPERATIONACCURACY[")
        end = ogc_wkt_2019.find("]", start) + 1
        return ogc_wkt_2019[start:end]
    
    def substitute_names_extracted_from_ogc_wkt(self, ogc_wkt_output, esri_wkt_output):
        """
        Method that extracts name for CRS and datum from WKT and replaces the
        Pyproj naming with the naming from OGC. This method is only used for WKT
        that contains custom definitions to preserve the original naming.

        Ex:
        Original name: 'ST_ITRF2008(2013.8)_D1300002'
        pyproj name: D_ST_ITRF2008_2013_8_D1300002 (adding "D_" and removes parentheses)
        """
        pyproj_naming = self.extract_names_from_ogc_wkt(esri_wkt_output, ogc_wkt_from_repo= ogc_wkt_output)
        ogc_naming = self.extract_names_from_ogc_wkt(ogc_wkt_output, ogc_wkt_from_repo= ogc_wkt_output)
        if pyproj_naming and ogc_naming:
            for key in pyproj_naming:
                esri_wkt_output = esri_wkt_output.replace(pyproj_naming[key], ogc_naming[key])

        return esri_wkt_output

    def generate_esri_wkt_based_on_ogc_wkt1(self, ogc_wkt1_output: str, ogc_wkt2_output: str) -> str:
        """
        The main method for converting the transformation WKT from OGC to ESRI format.
        """
        try:
            authcode = GeogTran.get_authcode_from_ct_wkt2(ogc_wkt2_output)
            code_value = authcode.split(":")[-1]
            accuracy = EsriWktCTgenerator.extract_ct_accuracy_from_wkt2(ogc_wkt2_output)
            transform_method = self.extract_geogtran_method(ogc_wkt1_output)
            esri_wkt_output = self.OGC_WKT_to_ESRI_WKT_trans(ogc_wkt1_output,['AXIS','AUTHORITY'], code_value, accuracy)
            esri_wkt_output = esri_wkt_output.translate(str.maketrans({' ': '_', '/': '', '(': '', ')': ''}))
            esri_wkt_output = self.remove_quotationMarks_from_numbers_in_wkt(esri_wkt_output)

            #  Mapping transformation methods name from OGC to ESRI
            for ogc_name, esri_name in EsriWktCTgenerator.OGC_TO_ESRI_MAPPING.items():
                esri_wkt_output = re.sub(ogc_name, esri_name, esri_wkt_output, flags=re.IGNORECASE)

            # Mapping grid transformation parameters from OGC to ESRI
            if any(ele in transform_method.upper() for ele in ["NADCON","HARN","NTV2"]):
                esri_wkt_output = self.map_grid_trans_parameter_ogc_to_esri(esri_wkt_output, code_value)

            # PROJ consistently adds GCS_ as a prefix to every geographic CRS, even if the ESRI PE does not have this prefix. 
            # To comply with the ESRI PE, renaming is therefore necessary. If a custom definition adds the original name of CT extracted from the OGC WKT.
            if 'EPSG' in self.get_authority_from_ogc_wkt(ogc_wkt1_output).upper():
                esri_wkt_output = self.replace_geogcs_name_with_PE_name(esri_wkt_output, ogc_wkt1_output, trans_wkt=True)
            else: # add "original" name (not modified by pyproj) if custom CRS
                esri_wkt_output = self.substitute_names_extracted_from_ogc_wkt(ogc_wkt1_output, esri_wkt_output)

            return esri_wkt_output
    
        except Exception as e:
            logger.error(f"Failed to generate ESRI WKT based on OGC WKT1. Error: {e}")
            return None
    


if __name__ == '__main__':
    EsriWktDynamicGenerator()
